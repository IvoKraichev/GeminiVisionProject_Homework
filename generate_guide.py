#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

IMG_DIR = "/Users/pc/Downloads/GeminiVisionProject/docs/images"
OUTPUT_DOCX = "/Users/pc/Downloads/Ръководство_Упражнения_Интегриране_на_приложения_с_ИИ_Пашев.docx"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def add_code_block(doc, code_text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(code_text)
    run.font.name = "Courier New"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(15, 23, 42)
    doc.add_paragraph()

def add_figure(doc, img_filename, caption_text, width_inches=6.0):
    img_path = os.path.join(IMG_DIR, img_filename)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        run_cap = p_cap.add_run(caption_text)
        run_cap.italic = True
        run_cap.font.size = Pt(10)
        run_cap.font.color.rgb = RGBColor(71, 85, 105)

def build_document():
    doc = Document()

    # Настройка на полетата на страницата
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    # Базов стил
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Arial'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(15, 23, 42)

    # ==================== ТИТУЛНА СТРАНИЦА ====================
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(36)
    r_uni = p_uni.add_run("ПЛОВДИВСКИ УНИВЕРСИТЕТ „ПАИСИЙ ХИЛЕНДАРСКИ“\nФАКУЛТЕТ ПО МАТЕМАТИКА И ИНФОРМАТИКА")
    r_uni.bold = True
    r_uni.font.size = Pt(14)
    r_uni.font.color.rgb = RGBColor(30, 58, 138)

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_line = p_line.add_run("────────────────────────────────────────────────────────")
    r_line.font.color.rgb = RGBColor(148, 163, 184)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(48)
    p_title.paragraph_format.space_after = Pt(16)
    r_title = p_title.add_run("РЪКОВОДСТВО ЗА ЛАБОРАТОРНИ УПРАЖНЕНИЯ")
    r_title.bold = True
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = RGBColor(15, 23, 42)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run("по избираема дисциплина\n„Интегриране на приложения с ИИ“")
    r_sub.bold = True
    r_sub.font.size = Pt(16)
    r_sub.font.color.rgb = RGBColor(37, 99, 235)

    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_before = Pt(18)
    p_topic.paragraph_format.space_after = Pt(48)
    r_topic = p_topic.add_run(
        "Тема: Проектиране, разработка и автоматизирано тестване на ASP.NET Core 8 уеб приложение\n"
        "за мултимодална комуникация и анализ на изображения с Google Gemini AI (Google AI Studio)"
    )
    r_topic.font.size = Pt(12.5)
    r_topic.italic = True

    p_author = doc.add_paragraph()
    p_author.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_author.paragraph_format.space_before = Pt(60)
    r_author = p_author.add_run("Преподавател / Ръководител на упражненията:\nгл. ас. д-р Георги Пашев")
    r_author.bold = True
    r_author.font.size = Pt(13)
    r_author.font.color.rgb = RGBColor(15, 23, 42)

    p_city = doc.add_paragraph()
    p_city.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_city.paragraph_format.space_before = Pt(70)
    r_city = p_city.add_run("Пловдив, 2026 г.")
    r_city.font.size = Pt(11)
    r_city.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_page_break()

    # ==================== СЪДЪРЖАНИЕ И ЦЕЛИ ====================
    h1 = doc.add_heading("1. Увод и учебни цели на лабораторното упражнение", level=1)
    p = doc.add_paragraph(
        "Настоящото методическо ръководство е предназначено за студентите от Факултета по математика и информатика (ФМИ) "
        "към Пловдивския университет „Паисий Хилендарски“, изучаващи избираемата дисциплина „Интегриране на приложения с ИИ“ "
        "при гл. ас. д-р Георги Пашев. Основната цел на упражнението е студентите да придобият практически умения за "
        "изграждане на съвременни сървърни уеб приложения на платформата ASP.NET Core (.NET 8), които осъществяват "
        "мултимодална комуникация (текст + изображение) с големи езикови и визуални модели от фамилията Google Gemini през REST API."
    )

    doc.add_heading("Основни образователни и практически задачи:", level=2)
    goals = [
        "Разбиране на концепцията за мултимодални заявки (Multimodal Prompting) към генеративен ИИ – комбиниране на текстови инструкции (Prompt) и бинарни изображения, кодирани в Base64 формат.",
        "Архитектурно разделение на отговорностите в ASP.NET Core 8 чрез шаблоните Dependency Injection (DI), Options Pattern и Typed HttpClient.",
        "Избор на подходящ мултимодален модел от Google AI Studio (напр. gemini-2.5-flash и gemini-2.5-pro) при работа със стандартни или безплатни (Free-tier) API ключове, осигуряващи пълна поддръжка на визуален анализ (Vision).",
        "Създаване на интерактивен уеб потребителски интерфейс (HTML5 / CSS3 / Fetch API) с възможност за качване на снимка от диск или динамично генериране на тестови диаграми чрез HTML5 Canvas.",
        "Написване на модулни тестове (Unit Tests) с рамката xUnit за изолирано тестване на бизнес логиката и контролера без реални мрежови извиквания.",
        "Провеждане на автоматизирано интеграционно тестване на потребителския интерфейс чрез MCP браузър агент (BrowserOS Neo)."
    ]
    for g in goals:
        doc.add_paragraph(g, style='List Bullet')

    # ==================== РАЗДЕЛ 2: ТЕОРЕТИЧНА ОСНОВА ====================
    doc.add_heading("2. Мултимодална комуникация с Google Gemini API през Google AI Studio", level=1)
    doc.add_paragraph(
        "Google AI Studio предоставя унифициран REST интерфейс (Generative Language API) за достъп до моделите Gemini. "
        "Когато изпращаме заявка за анализ на изображение към крайната точка (endpoint) generateContent, JSON тялото на "
        "HTTP POST заявката съдържа масив contents, в който елементът parts комбинира текстовия промпт и обект inline_data "
        "с MIME типа на изображението (image/png, image/jpeg, image/webp) и неговото Base64 представяне."
    )

    doc.add_heading("Важна бележка относно избора на модел при безплатен (Free-tier) API ключ:", level=2)
    doc.add_paragraph(
        "При използване на безплатен API ключ от Google AI Studio някои експериментални или по-нови модели от серията Gemini 3 "
        "могат да имат ограничения в квотите или редуцирана мултимодална (vision) функционалност. За гарантирана стабилност, "
        "бързодействие и пълна поддръжка на визуален анализ на изображения в настоящия проект по подразбиране се използва "
        "моделът gemini-2.5-flash (както и gemini-2.5-pro за сложни логически задачи)."
    )

    doc.add_paragraph("Структура на HTTP POST заявката към Google Gemini REST API:")
    json_sample = """POST https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=<YOUR_GEMINI_API_KEY>
Content-Type: application/json

{
  "contents": [
    {
      "parts": [
        {
          "text": "Опиши подробно какво се вижда на това изображение на български език."
        },
        {
          "inline_data": {
            "mime_type": "image/png",
            "data": "<BASE64_ENCODED_IMAGE_BYTES>"
          }
        }
      ]
    }
  ]
}"""
    add_code_block(doc, json_sample)

    # ==================== РАЗДЕЛ 3: UML АРХИТЕКТУРА ====================
    doc.add_heading("3. Архитектура на приложението и UML моделиране", level=1)
    doc.add_paragraph(
        "За да бъде кодът лесен за поддръжка, разширяване и модулно тестване, приложението GeminiVisionApp е проектирано "
        "съгласно принципите на чистата архитектура и инверсията на зависимостите (SOLID). По-долу са представени трите "
        "основни UML диаграми, описващи статичната структура, динамичното поведение и случаите на употреба на системата."
    )

    h = doc.add_heading("3.1. UML Диаграма на случаите на употреба и компонентите (Use Case Diagram)", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "Потребителят (студент или преподавател) взаимодейства с уеб интерфейса чрез три основни случая на употреба: "
        "качване на изображение (или генериране на тестова фигура), избор на Gemini модел и текстово задание, и стартиране "
        "на мултимодалния анализ, който комуникира с външната система Google AI Studio."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "uml_03_usecase.png", "Фигура 1. UML диаграма на случаите на употреба и системния контекст на GeminiVisionApp.", width_inches=6.2)

    h = doc.add_heading("3.2. UML Клас диаграма (Class Diagram)", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "Клас диаграмата илюстрира връзките между уеб контролера VisionController, абстракцията IGeminiVisionService, "
        "конкретната имплементация GeminiVisionService, конфигурационния клас GeminiOptions и моделите за пренос на данни "
        "(ImageAnalysisRequest и ImageAnalysisResult)."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "uml_01_class.png", "Фигура 2. UML Клас диаграма на ASP.NET Core 8 приложението за мултимодален анализ.", width_inches=6.0)

    h = doc.add_heading("3.3. UML Диаграма на последователността (Sequence Diagram)", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "Диаграмата на последователността проследява пълния жизнен цикъл на една мултимодална заявка – от изпращането на "
        "multipart/form-data от браузъра към контролера, преобразуването на файла в масив от байтове и Base64 низ, "
        "извикването на Google Gemini REST API и извличането на генерираното описание."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "uml_02_sequence.png", "Фигура 3. UML Диаграма на последователността при обработка на качена снимка.", width_inches=6.0)

    doc.add_page_break()

    # ==================== РАЗДЕЛ 4: СТЪПКА ПО СТЪПКА РЕАЛИЗАЦИЯ ====================
    doc.add_heading("4. Практическа реализация на ASP.NET Core 8 проекта", level=1)
    doc.add_paragraph(
        "Решението (Solution) носи името GeminiVisionProject и се състои от два проекта: основното уеб приложение "
        "GeminiVisionApp и тестовия проект GeminiVisionApp.Tests."
    )

    doc.add_heading("4.1. Инсталиране на локален .NET 8 SDK (при липса на глобална инсталация)", level=2)
    doc.add_paragraph(
        "В лабораторна среда или на компютри без предварително инсталиран .NET SDK, компилаторът може да бъде свален "
        "еднократно в отделна папка (напр. ~/Downloads/dotnet-sdk), за да се използва многократно без повторно изтегляне:"
    )
    dotnet_install_cmd = """mkdir -p ~/Downloads/dotnet-sdk
curl -fsSL https://dot.net/v1/dotnet-install.sh -o ~/Downloads/dotnet-sdk/dotnet-install.sh
chmod +x ~/Downloads/dotnet-sdk/dotnet-install.sh
~/Downloads/dotnet-sdk/dotnet-install.sh --channel 8.0 --install-dir ~/Downloads/dotnet-sdk

# Създаване на решението и проектите:
mkdir -p ~/Downloads/GeminiVisionProject && cd ~/Downloads/GeminiVisionProject
~/Downloads/dotnet-sdk/dotnet new sln -n GeminiVisionProject
~/Downloads/dotnet-sdk/dotnet new web -n GeminiVisionApp --no-https
~/Downloads/dotnet-sdk/dotnet new xunit -n GeminiVisionApp.Tests
~/Downloads/dotnet-sdk/dotnet sln add GeminiVisionApp/GeminiVisionApp.csproj
~/Downloads/dotnet-sdk/dotnet sln add GeminiVisionApp.Tests/GeminiVisionApp.Tests.csproj
~/Downloads/dotnet-sdk/dotnet add GeminiVisionApp.Tests/GeminiVisionApp.Tests.csproj reference GeminiVisionApp/GeminiVisionApp.csproj"""
    add_code_block(doc, dotnet_install_cmd)

    doc.add_heading("4.2. Модели за данни и конфигурация (Models/GeminiModels.cs)", level=2)
    doc.add_paragraph(
        "Дефинираме строго типизирани класове за входящата заявка, резултата от анализа и настройките на Google Gemini API:"
    )
    code_models = """namespace GeminiVisionApp.Models;

public class ImageAnalysisRequest
{
    public string Prompt { get; set; } = "Опиши подробно какво се вижда на това изображение на български език.";
    public string ModelName { get; set; } = "gemini-2.5-flash";
    public byte[] ImageBytes { get; set; } = Array.Empty<byte>();
    public string MimeType { get; set; } = "image/png";
    public string FileName { get; set; } = string.Empty;
}

public class ImageAnalysisResult
{
    public bool Success { get; set; }
    public string Description { get; set; } = string.Empty;
    public string ModelUsed { get; set; } = string.Empty;
    public string PromptUsed { get; set; } = string.Empty;
    public string? ErrorMessage { get; set; }
    public long ElapsedMilliseconds { get; set; }
    public int ImageSizeBytes { get; set; }
    public string MimeType { get; set; } = string.Empty;
}

public class GeminiOptions
{
    public const string SectionName = "Gemini";
    public string ApiKey { get; set; } = string.Empty;
    public string DefaultModel { get; set; } = "gemini-2.5-flash";
    public string BaseUrl { get; set; } = "https://generativelanguage.googleapis.com/v1beta/models";
}"""
    add_code_block(doc, code_models)

    doc.add_heading("4.3. Интерфейс и сервизен слой (Services/IGeminiVisionService.cs и GeminiVisionService.cs)", level=2)
    doc.add_paragraph(
        "Сервизният клас отговаря за валидацията на входните данни, Base64 кодирането на качената снимка, изпращането на "
        "HTTP POST заявката и десериализацията на върнатия JSON отговор от Google Gemini."
    )
    code_service = """using System.Diagnostics;
using System.Text;
using System.Text.Encodings.Web;
using System.Text.Json;
using GeminiVisionApp.Models;
using Microsoft.Extensions.Options;

namespace GeminiVisionApp.Services;

public interface IGeminiVisionService
{
    Task<ImageAnalysisResult> AnalyzeImageAsync(
        ImageAnalysisRequest request,
        CancellationToken cancellationToken = default);
}

public class GeminiVisionService : IGeminiVisionService
{
    private readonly HttpClient _httpClient;
    private readonly GeminiOptions _options;
    private readonly ILogger<GeminiVisionService> _logger;

    private static readonly HashSet<string> SupportedMimeTypes = new(StringComparer.OrdinalIgnoreCase)
    {
        "image/png", "image/jpeg", "image/jpg", "image/webp", "image/gif"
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
        var stopwatch = Stopwatch.StartNew();

        if (request.ImageBytes == null || request.ImageBytes.Length == 0)
            return new ImageAnalysisResult { Success = false, ErrorMessage = "Липсват данни за изображението (празен файл)." };

        var mimeType = string.IsNullOrWhiteSpace(request.MimeType) ? "image/png" : request.MimeType.Trim();
        if (!SupportedMimeTypes.Contains(mimeType))
            return new ImageAnalysisResult { Success = false, ErrorMessage = $"Неподдържан формат: {mimeType}." };

        if (string.IsNullOrWhiteSpace(_options.ApiKey))
            return new ImageAnalysisResult { Success = false, ErrorMessage = "Не е конфигуриран Gemini API ключ." };

        var model = string.IsNullOrWhiteSpace(request.ModelName) ? _options.DefaultModel : request.ModelName.Trim();
        var prompt = string.IsNullOrWhiteSpace(request.Prompt)
            ? "Опиши подробно какво се вижда на това изображение на български език."
            : request.Prompt.Trim();

        var base64Image = Convert.ToBase64String(request.ImageBytes);

        var payload = new
        {
            contents = new[]
            {
                new
                {
                    parts = new object[]
                    {
                        new { text = prompt },
                        new { inline_data = new { mime_type = mimeType, data = base64Image } }
                    }
                }
            }
        };

        var jsonPayload = JsonSerializer.Serialize(payload, new JsonSerializerOptions
        {
            Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping
        });

        var endpointUrl = $"{_options.BaseUrl.TrimEnd('/')}/{model}:generateContent?key={Uri.EscapeDataString(_options.ApiKey)}";

        using var content = new StringContent(jsonPayload, Encoding.UTF8, "application/json");
        using var response = await _httpClient.PostAsync(endpointUrl, content, cancellationToken);
        var responseBody = await response.Content.ReadAsStringAsync(cancellationToken);
        stopwatch.Stop();

        if (!response.IsSuccessStatusCode)
        {
            return new ImageAnalysisResult
            {
                Success = false,
                ModelUsed = model,
                ElapsedMilliseconds = stopwatch.ElapsedMilliseconds,
                ErrorMessage = $"Грешка от Gemini API ({(int)response.StatusCode})"
            };
        }

        var extractedText = ExtractTextFromResponse(responseBody);
        return new ImageAnalysisResult
        {
            Success = true,
            Description = extractedText,
            ModelUsed = model,
            PromptUsed = prompt,
            MimeType = mimeType,
            ImageSizeBytes = request.ImageBytes.Length,
            ElapsedMilliseconds = stopwatch.ElapsedMilliseconds
        };
    }

    public static string ExtractTextFromResponse(string jsonResponse)
    {
        using var doc = JsonDocument.Parse(jsonResponse);
        if (doc.RootElement.TryGetProperty("candidates", out var candidates) && candidates.GetArrayLength() > 0)
        {
            var parts = candidates[0].GetProperty("content").GetProperty("parts");
            var sb = new StringBuilder();
            foreach (var part in parts.EnumerateArray())
            {
                if (part.TryGetProperty("text", out var textProp))
                    sb.AppendLine(textProp.GetString());
            }
            return sb.ToString().Trim();
        }
        return string.Empty;
    }
}"""
    add_code_block(doc, code_service)

    doc.add_heading("4.4. Уеб контролер (Controllers/VisionController.cs) и конфигурация (Program.cs)", level=2)
    doc.add_paragraph(
        "Контролерът VisionController предоставя REST крайна точка POST /api/vision/analyze, която приема качената снимка "
        "чрез интерфейса IFormFile, копира потока в паметта и извиква сервиза IGeminiVisionService:"
    )
    code_controller = """using GeminiVisionApp.Models;
using GeminiVisionApp.Services;
using Microsoft.AspNetCore.Mvc;

namespace GeminiVisionApp.Controllers;

[ApiController]
[Route("api/[controller]")]
public class VisionController : ControllerBase
{
    private readonly IGeminiVisionService _visionService;

    public VisionController(IGeminiVisionService visionService)
    {
        _visionService = visionService;
    }

    [HttpPost("analyze")]
    public async Task<ActionResult<ImageAnalysisResult>> Analyze(
        [FromForm] IFormFile? image,
        [FromForm] string? prompt,
        [FromForm] string? model,
        CancellationToken cancellationToken = default)
    {
        if (image == null || image.Length == 0)
            return BadRequest(new ImageAnalysisResult { Success = false, ErrorMessage = "Моля, качете валидно изображение." });

        using var memoryStream = new MemoryStream();
        await image.CopyToAsync(memoryStream, cancellationToken);

        var request = new ImageAnalysisRequest
        {
            ImageBytes = memoryStream.ToArray(),
            MimeType = image.ContentType,
            FileName = image.FileName,
            Prompt = prompt ?? "Опиши подробно какво се вижда на това изображение на български език.",
            ModelName = model ?? "gemini-2.5-flash"
        };

        var result = await _visionService.AnalyzeImageAsync(request, cancellationToken);
        return result.Success ? Ok(result) : BadRequest(result);
    }
}"""
    add_code_block(doc, code_controller)

    doc.add_paragraph("Конфигурация във файла appsettings.json (с примерен маркер за API ключ):")
    code_appsettings = """{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "Gemini": {
    "ApiKey": "<ВАШИЯТ_GOOGLE_AI_STUDIO_API_KEY>",
    "DefaultModel": "gemini-2.5-flash",
    "BaseUrl": "https://generativelanguage.googleapis.com/v1beta/models"
  }
}"""
    add_code_block(doc, code_appsettings)

    # ==================== РАЗДЕЛ 5: МОДУЛНИ ТЕСТОВЕ (UNIT TESTS) ====================
    doc.add_heading("5. Модулно тестване (Unit Testing) с xUnit", level=1)
    doc.add_paragraph(
        "В проекта GeminiVisionApp.Tests са реализирани 7 модулни теста с рамката xUnit. За да се тества сервизът "
        "GeminiVisionService изолирано без извършване на реални интернет заявки към сървърите на Google, се използва "
        "специализиран FakeHttpMessageHandler, който прихваща изходящите HTTP заявки, проверява дали изображението е "
        "правилно кодирано в Base64 формат и симулира JSON отговор от Gemini API."
    )

    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Име на Unit теста"
    hdr_cells[1].text = "Тестван компонент"
    hdr_cells[2].text = "Очакван резултат и проверка"
    for c in hdr_cells:
        set_cell_background(c, "DBEAFE")
        for p in c.paragraphs:
            for r in p.runs:
                r.bold = True

    tests_data = [
        ("AnalyzeImageAsync_EmptyImageBytes_ReturnsValidationError", "GeminiVisionService", "Отхвърля празен масив от байтове без извикване на HTTP клиента."),
        ("AnalyzeImageAsync_UnsupportedMimeType_ReturnsValidationError", "GeminiVisionService", "Отхвърля неподдържани файлови формати (напр. application/pdf)."),
        ("AnalyzeImageAsync_MissingApiKey_ReturnsConfigurationError", "GeminiVisionService", "Проверява наличието на конфигуриран API ключ."),
        ("AnalyzeImageAsync_ValidRequest_SendsBase64AndReturnsExtractedDescription", "GeminiVisionService", "Проверява Base64 кодирането, URL адреса и извличането на текста от JSON."),
        ("AnalyzeImageAsync_ApiErrorStatusCode_ReturnsFormattedErrorMessage", "GeminiVisionService", "Обработва коректно HTTP 400/500 грешки от Google Gemini API."),
        ("VisionController_Analyze_NullFile_ReturnsBadRequest", "VisionController", "Връща HTTP 400 BadRequest при липса на прикачен файл."),
        ("VisionController_Analyze_ValidFile_ReturnsOkWithResult", "VisionController", "Връща HTTP 200 OK с попълнен обект ImageAnalysisResult.")
    ]
    for name, comp, desc in tests_data:
        row_cells = table.add_row().cells
        row_cells[0].text = name
        row_cells[1].text = comp
        row_cells[2].text = desc

    doc.add_paragraph()
    doc.add_paragraph("Изход от изпълнението на модулните тестове в терминала:")
    test_output = """$ ~/Downloads/dotnet-sdk/dotnet test GeminiVisionProject.sln
Test run for GeminiVisionApp.Tests.dll (.NETCoreApp,Version=v8.0)
Starting test execution, please wait...
  Passed GeminiVisionServiceTests.AnalyzeImageAsync_UnsupportedMimeType_ReturnsValidationError [9 ms]
  Passed GeminiVisionServiceTests.AnalyzeImageAsync_ApiErrorStatusCode_ReturnsFormattedErrorMessage [29 ms]
  Passed GeminiVisionServiceTests.VisionController_Analyze_NullFile_ReturnsBadRequest [5 ms]
  Passed GeminiVisionServiceTests.AnalyzeImageAsync_ValidRequest_SendsBase64AndReturnsExtractedDescription [4 ms]
  Passed GeminiVisionServiceTests.AnalyzeImageAsync_EmptyImageBytes_ReturnsValidationError [< 1 ms]
  Passed GeminiVisionServiceTests.VisionController_Analyze_ValidFile_ReturnsOkWithResult [6 ms]
  Passed GeminiVisionServiceTests.AnalyzeImageAsync_MissingApiKey_ReturnsConfigurationError [< 1 ms]

Test Run Successful.
Total tests: 7 | Passed: 7 | Failed: 0 | Total time: 0.6467 Seconds"""
    add_code_block(doc, test_output)

    doc.add_page_break()

    # ==================== РАЗДЕЛ 6: ИНТЕГРАЦИОННО ТЕСТВАНЕ С BROWSEROS NEO ====================
    h = doc.add_heading("6. Автоматизирано тестване на интерфейса чрез MCP браузър агент BrowserOS Neo", level=1)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "След успешното преминаване на модулните тестове приложението се стартира локално на порт 5099 и се тества "
        "в реален браузър чрез Model Context Protocol (MCP) и браузър агента BrowserOS Neo. По-долу са документирани "
        "стъпките от теста и заснетите екрани (Screenshots) на потребителския интерфейс."
    )
    p.paragraph_format.keep_with_next = True

    h = doc.add_heading("6.1. Начален екран на приложението Gemini Multimodal Vision Studio", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "При отваряне на адрес http://localhost:5099 в BrowserOS Neo се зарежда двуколонният интерфейс на приложението. "
        "В лявата част се намират контролите за избор на файл, бутоните за генериране на тестови изображения, падащото меню "
        "за избор на модел (gemini-2.5-flash или gemini-2.5-pro) и текстовото поле за задание (Prompt)."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "ui_01_initial.png", "Фигура 4. Начален изглед на уеб интерфейса, заснет с браузър агента BrowserOS Neo.", width_inches=4.4)

    doc.add_page_break()

    h = doc.add_heading("6.2. Зареждане и преглед на изображение за анализ", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "Чрез браузър агента се активира бутонът „Генерирай примерна схема: ИИ Архитектура“, който синтезира PNG изображение "
        "на архитектурна блокова схема и го прикачва автоматично към формата за качване. Изображението се визуализира "
        "веднага в секцията „Преглед на избраното изображение“."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "ui_02_image_loaded.png", "Фигура 5. Заредено тестово изображение с визуализация преди изпращане към Gemini API.", width_inches=4.6)

    doc.add_page_break()

    h = doc.add_heading("6.3. Мултимодален анализ на архитектурна схема с модел gemini-2.5-flash", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "При натискане на бутона „Анализирай изображението с Gemini AI“ браузърът изпраща POST заявка към /api/vision/analyze. "
        "Моделът gemini-2.5-flash анализира визуалните елементи и връща структурирано описание на български език, "
        "разпознавайки точно трите цветни блока (Web Browser, ASP.NET Core 8, Google Gemini), стрелките между тях и надписите."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "ui_03_analysis_architecture.png", "Фигура 6. Успешно генерирано описание на архитектурната диаграма от модела gemini-2.5-flash.", width_inches=4.6)

    doc.add_page_break()

    h = doc.add_heading("6.4. Втори тест: Разпознаване на геометрични обекти и цветове", level=2)
    h.paragraph_format.keep_with_next = True
    p = doc.add_paragraph(
        "За проверка на обобщаващата способност на модела чрез BrowserOS Neo е проведен и втори тест с изображение, "
        "съдържащо геометрични фигури (червен кръг, син квадрат и зелен триъгълник) върху светъл фон. Моделът идентифицира "
        "безупречно формите, техните цветове, разположение и заглавния текст."
    )
    p.paragraph_format.keep_with_next = True
    add_figure(doc, "ui_04_analysis_shapes.png", "Фигура 7. Резултат от мултимодалния анализ на геометрични фигури през BrowserOS Neo.", width_inches=4.6)

    doc.add_page_break()

    # ==================== РАЗДЕЛ 7: ЗАДАЧИ ЗА САМОСТОЯТЕЛНА РАБОТА ====================
    doc.add_heading("7. Задачи за самостоятелна работа на студентите", level=1)
    tasks = [
        "Задача 1 (Структуриран JSON изход): Разширете метода AnalyzeImageAsync така, че да подава параметър generationConfig с responseMimeType = \"application/json\", за да връща списък от разпознатите обекти като структуриран JSON масив.",
        "Задача 2 (Сравнение на модели): Изпълнете един и същ сложен визуален промпт (напр. разчитане на ръкописен текст или таблица от снимка) с моделите gemini-2.5-flash и gemini-2.5-pro и сравнете времето за отговор (ElapsedMilliseconds) и детайлността на описанието.",
        "Задача 3 (Мулти-изображения): Модифицирайте VisionController и потребителския интерфейс така, че да позволяват едновременно качване на две изображения и промпт за откриване на разликите или приликите между тях.",
        "Задача 4 (Допълнителни Unit тестове): Добавете модулен тест в GeminiVisionApp.Tests, който проверява поведението на сервиза при празен масив candidates във върнатия JSON отговор."
    ]
    for t in tasks:
        doc.add_paragraph(t, style='List Number')

    doc.save(OUTPUT_DOCX)
    print(f"Успешно генериран DOCX файл: {OUTPUT_DOCX}")

if __name__ == "__main__":
    build_document()
