using GeminiVisionApp.Models;
using GeminiVisionApp.Services;
using Microsoft.AspNetCore.Mvc;

namespace GeminiVisionApp.Controllers;

[ApiController]
[Route("api/[controller]")]
public class VisionController : ControllerBase
{
    private readonly IGeminiVisionService _visionService;
    private readonly ILogger<VisionController> _logger;

    public VisionController(IGeminiVisionService visionService, ILogger<VisionController> logger)
    {
        _visionService = visionService ?? throw new ArgumentNullException(nameof(visionService));
        _logger = logger ?? throw new ArgumentNullException(nameof(logger));
    }

    /// <summary>
    /// Приема качена снимка (multipart/form-data) и текстов промпт и връща описание от Gemini AI.
    /// </summary>
    [HttpPost("analyze")]
    public async Task<ActionResult<ImageAnalysisResult>> Analyze(
        [FromForm] IFormFile? image,
        [FromForm] IFormFile? secondImage,
        [FromForm] string? prompt,
        [FromForm] string? model,
        CancellationToken cancellationToken = default)
    {
        if (image == null || image.Length == 0)
        {
            return BadRequest(new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = "Моля, изберете първото изображение."
            });
        }

        if (secondImage == null || secondImage.Length == 0)
        {
            return BadRequest(new ImageAnalysisResult
            {
                Success = false,
                ErrorMessage = "Моля, изберете и второто изображение."
            });
        }

        await using var firstStream = new MemoryStream();
        await image.CopyToAsync(firstStream, cancellationToken);

        await using var secondStream = new MemoryStream();
        await secondImage.CopyToAsync(secondStream, cancellationToken);

        var request = new ImageAnalysisRequest
        {
            ImageBytes = firstStream.ToArray(),
            MimeType = string.IsNullOrWhiteSpace(image.ContentType) ? "image/png" : image.ContentType,
            FileName = image.FileName,

            SecondImageBytes = secondStream.ToArray(),
            SecondMimeType = string.IsNullOrWhiteSpace(secondImage.ContentType) ? "image/png" : secondImage.ContentType,
            SecondFileName = secondImage.FileName,

            Prompt = string.IsNullOrWhiteSpace(prompt)
                ? "Сравни двете изображения и посочи приликите и разликите."
                : prompt.Trim(),
            ModelName = string.IsNullOrWhiteSpace(model) ? "gemini-3.8-flash" : model.Trim()
        };

        _logger.LogInformation("Сравняване на изображенията '{FirstFile}' и '{SecondFile}' с модел {Model}",
            request.FileName, request.SecondFileName, request.ModelName);

        var result = await _visionService.AnalyzeImageAsync(request, cancellationToken);
        if (!result.Success)
        {
            return BadRequest(result);
        }

        return Ok(result);
    }

    /// <summary>
    /// Връща статус на услугата за проверка на работоспособността.
    /// </summary>
    [HttpGet("health")]
    public IActionResult Health()
    {
        return Ok(new
        {
            Status = "Healthy",
            Service = "Gemini Multimodal Vision API",
            Timestamp = DateTime.UtcNow
        });
    }
}
