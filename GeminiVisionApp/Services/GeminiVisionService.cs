using System.Diagnostics;
using System.Text;
using System.Text.Encodings.Web;
using System.Text.Json;
using GeminiVisionApp.Models;
using Microsoft.Extensions.Options;

namespace GeminiVisionApp.Services;

/// <summary>
/// Имплементация на услугата за мултимодален анализ на изображения чрез Google Gemini REST API.
/// </summary>
public class GeminiVisionService : IGeminiVisionService
{
    private readonly HttpClient _httpClient;
    private readonly GeminiOptions _options;
    private readonly ILogger<GeminiVisionService> _logger;

    private static readonly HashSet<string> SupportedMimeTypes = new(StringComparer.OrdinalIgnoreCase)
    {
        "image/png",
        "image/jpeg",
        "image/jpg",
        "image/webp",
        "image/gif"
    };

    public GeminiVisionService(
        HttpClient httpClient,
        IOptions<GeminiOptions> options,
        ILogger<GeminiVisionService> logger)
    {
        _httpClient = httpClient ?? throw new ArgumentNullException(nameof(httpClient));
        _options = options?.Value ?? throw new ArgumentNullException(nameof(options));
        _logger = logger ?? throw new ArgumentNullException(nameof(logger));
    }

    public async Task<ImageAnalysisResult> AnalyzeImageAsync(
        ImageAnalysisRequest request,
        CancellationToken cancellationToken = default)
    {
        if (request == null)
        {
            throw new ArgumentNullException(nameof(request));
        }

        var stopwatch = Stopwatch.StartNew();

        // Валидация на изображението
        if (request.ImageBytes == null || request.ImageBytes.Length == 0)
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = "Липсват данни за първото изображение."
            };
        }

        if (request.SecondImageBytes == null || request.SecondImageBytes.Length == 0)
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = "Липсват данни за второто изображение."
            };
        }

        // Валидация на MIME типа
        var mimeType1 = NormalizeMimeType(request.MimeType);
        var mimeType2 = NormalizeMimeType(request.SecondMimeType);

        if (!SupportedMimeTypes.Contains(mimeType1))
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = $"Неподдържан формат на първото изображение: {mimeType1}."
            };
        }

        if (!SupportedMimeTypes.Contains(mimeType2))
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = $"Неподдържан формат на второто изображение: {mimeType2}."
            };
        }

        var combinedMimeTypes = $"{mimeType1}, {mimeType2}";
        var totalImageSize = request.ImageBytes.Length + request.SecondImageBytes.Length;

        // Валидация на API ключа
        if (string.IsNullOrWhiteSpace(_options.ApiKey))
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = "Не е конфигуриран Gemini API ключ."
            };
        }

        var model = string.IsNullOrWhiteSpace(request.ModelName)
            ? _options.DefaultModel
            : request.ModelName.Trim();

        var prompt = string.IsNullOrWhiteSpace(request.Prompt)
            ? "Опиши подробно какво се вижда на това изображение на български език."
            : request.Prompt.Trim();

        var promptForModel = $"""
            {prompt}

            Сравни първото и второто изображение. Открий видимите прилики и разлики.
            Върни само валиден JSON масив без Markdown огради и без текст извън масива.
            Всеки елемент трябва да съдържа полетата:
            name, category, color, location и description.
            Използвай "Прилика" или "Разлика" в category.
            В name посочи кратко какво сравняваш.
            В location уточни дали се отнася до първото изображение,
            второто изображение или до двете.
            Не измисляй детайли. Ако няма установими прилики или разлики, върни [].
            """.Trim();

        var base64Image1 = Convert.ToBase64String(request.ImageBytes);
        var base64Image2 = Convert.ToBase64String(request.SecondImageBytes);

        // Формиране на JSON payload за generateContent
        var payload = new
        {
            contents = new[]
            {
                new
                {
                    parts = new object[]
                    {
                        new { text = promptForModel },
                        new
                        {
                            inline_data = new
                            {
                                mime_type = mimeType1,
                                data = base64Image1
                            }
                        },
                        new
                        {
                            inline_data = new
                            {
                                mime_type = mimeType2,
                                data = base64Image2
                            }
                        }
                    }
                }
            },
            generationConfig = new
            {
                responseMimeType = "application/json",
                responseJsonSchema = new
                {
                    type = "array",
                    items = new
                    {
                        type = "object",
                        properties = new
                        {
                            name = new { type = "string" },
                            category = new { type = "string" },
                            color = new { type = "string" },
                            location = new { type = "string" },
                            description = new { type = "string" }
                        },
                        required = new[] 
                        { 
                            "name", 
                            "category", 
                            "color", 
                            "location", 
                            "description" 
                        },
                        additionalProperties = false
                    }
                }
            }
        };

        var jsonPayload = JsonSerializer.Serialize(payload, new JsonSerializerOptions
        {
            Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping
        });
        var baseUrl = _options.BaseUrl.TrimEnd('/');
        var endpointUrl = $"{baseUrl}/{model}:generateContent";

        try
        {
            using var httpRequest = new HttpRequestMessage(HttpMethod.Post, endpointUrl);
            httpRequest.Headers.Add("x-goog-api-key", _options.ApiKey);
            httpRequest.Content = new StringContent(
                jsonPayload,
                Encoding.UTF8,
                "application/json");

            using var response = await _httpClient.SendAsync(httpRequest, cancellationToken);
            var responseBody = await response.Content.ReadAsStringAsync(cancellationToken);

            stopwatch.Stop();

            if (!response.IsSuccessStatusCode)
            {
                _logger.LogWarning("Gemini API върна грешка {StatusCode}: {Body}", response.StatusCode, responseBody);
                return new ImageAnalysisResult
                {
                    Success = false,
                    ModelUsed = model,
                    PromptUsed = prompt,
                    MimeType = combinedMimeTypes,
                    ImageSizeBytes = totalImageSize,
                    ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                    ErrorMessage = $"Грешка от Gemini API ({(int)response.StatusCode}): {ExtractApiError(responseBody)}"
                };
            }

            var extractedText = ExtractTextFromResponse(responseBody);
            if (string.IsNullOrWhiteSpace(extractedText))
            {
                return new ImageAnalysisResult
                {
                    Success = false,
                    ModelUsed = model,
                    PromptUsed = promptForModel,
                    MimeType = combinedMimeTypes,
                    ImageSizeBytes = totalImageSize,
                    ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                    ErrorMessage = "Моделът не върна JSON масив с разпознати обекти."
                };
            }

            List<DetectedObject>? detectedObjects;

            try
            {
                detectedObjects = JsonSerializer.Deserialize<List<DetectedObject>>(
                    extractedText,
                    new JsonSerializerOptions
                    {
                        PropertyNameCaseInsensitive = true
                    });

            }
            catch (JsonException)
            {
                return new ImageAnalysisResult
                {
                    Success = false,
                    ModelUsed = model,
                    PromptUsed = promptForModel,
                    MimeType = combinedMimeTypes,
                    ImageSizeBytes = totalImageSize,
                    ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                    ErrorMessage = "Отговорът на модела не е валиден JSON масив."
                };

            }

            if (detectedObjects == null)
            {
                return new ImageAnalysisResult
                {
                    Success = false,
                    ModelUsed = model,
                    PromptUsed = promptForModel,
                    MimeType = combinedMimeTypes,
                    ImageSizeBytes = totalImageSize,
                    ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                    ErrorMessage = "Неуспешно десериализиране на списъка с обекти."
                };
            }

            var formattedJson = JsonSerializer.Serialize(
                detectedObjects, 
                new JsonSerializerOptions
                {
                    PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
                    WriteIndented = true,
                    Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping
                });

            return new ImageAnalysisResult
            {
                Success = true,
                Description = formattedJson,
                DetectedObjects = detectedObjects,
                ModelUsed = model,
                PromptUsed = promptForModel,
                MimeType = combinedMimeTypes,
                ImageSizeBytes = totalImageSize,
                ElapsedMilliseconds = stopwatch.ElapsedMilliseconds
            };
        }
        catch (Exception ex)
        {
            stopwatch.Stop();
            _logger.LogError(ex, "Изключение при комуникация с Gemini API.");
            return new ImageAnalysisResult
            {
                Success = false,
                ModelUsed = model,
                PromptUsed = promptForModel,
                MimeType = combinedMimeTypes,
                ImageSizeBytes = totalImageSize,
                ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                ErrorMessage = $"Грешка при свързване с Gemini API: {ex.Message}"
            };
        }
    }

    public static string ExtractTextFromResponse(string jsonResponse)
    {
        if (string.IsNullOrWhiteSpace(jsonResponse))
            return string.Empty;

        using var doc = JsonDocument.Parse(jsonResponse);
        var root = doc.RootElement;

        if (root.TryGetProperty("candidates", out var candidates) &&
            candidates.ValueKind == JsonValueKind.Array &&
            candidates.GetArrayLength() > 0)
        {
            var firstCandidate = candidates[0];
            if (firstCandidate.TryGetProperty("content", out var content) &&
                content.TryGetProperty("parts", out var parts) &&
                parts.ValueKind == JsonValueKind.Array)
            {
                var sb = new StringBuilder();
                foreach (var part in parts.EnumerateArray())
                {
                    if (part.TryGetProperty("text", out var textProp) &&
                        textProp.ValueKind == JsonValueKind.String)
                    {
                        sb.AppendLine(textProp.GetString());
                    }
                }
                return sb.ToString().Trim();
            }
        }

        return string.Empty;
    }

    private static string ExtractApiError(string jsonResponse)
    {
        if (string.IsNullOrWhiteSpace(jsonResponse))
            return "Празен отговор от сървъра.";

        try
        {
            using var doc = JsonDocument.Parse(jsonResponse);
            if (doc.RootElement.TryGetProperty("error", out var err) &&
                err.TryGetProperty("message", out var msg))
            {
                return msg.GetString() ?? jsonResponse;
            }
        }
        catch
        {
            // Игнориране на грешка при парсване на грешката
        }

        return jsonResponse;
    }

    private static string NormalizeMimeType(string? mimeType)
    {
        var normalized = string.IsNullOrWhiteSpace(mimeType) 
            ? "image/png" 
            : mimeType.Trim();

        return normalized.Equals("image/jpg", StringComparison.OrdinalIgnoreCase)
            ? "image/jpeg"
            : normalized;
    }
}
