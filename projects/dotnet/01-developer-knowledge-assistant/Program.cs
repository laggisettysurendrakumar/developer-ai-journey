using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using System.Text.RegularExpressions;

var sources = Knowledge.Load(Path.Combine(AppContext.BaseDirectory, "knowledge"));
var model = Environment.GetEnvironmentVariable("RAG_OLLAMA_MODEL");
if (model is not null && (!Regex.IsMatch(model, @"\A[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\z") || Regex.IsMatch(model, @"[:.-]cloud(?:$|[:.-])", RegexOptions.IgnoreCase)))
    throw new InvalidOperationException("Set RAG_OLLAMA_MODEL to an installed model name or leave it unset.");
var appBuilder = WebApplication.CreateBuilder(args);
var portText = appBuilder.Configuration["LabPort"];
var port = portText is null ? 0 : int.Parse(portText);
appBuilder.WebHost.ConfigureKestrel(k =>
{
    k.Listen(IPAddress.Loopback, port);
    k.Limits.MaxRequestBodySize = 8192;
});
using var localModel = new HttpClient(new SocketsHttpHandler
{
    UseProxy = false, AllowAutoRedirect = false
})
{
    BaseAddress = new Uri("http://127.0.0.1:11434"),
    MaxResponseContentBufferSize = 128 * 1024,
    Timeout = TimeSpan.FromSeconds(20)
};
await using var app = appBuilder.Build();
app.MapGet("/healthz", () => Results.Ok(new { mode = model is null ? "offline" : "local-model" }));
app.MapPost("/ask", async (Ask request, HttpContext http) =>
{
    http.Response.Headers.CacheControl = "no-store";
    var question = request.Question?.Trim();
    var role = request.Role ?? "learner";
    if (question is null || question.Length is < 1 or > 400 || !Knowledge.Roles.Contains(role))
        return Results.BadRequest(new { error = "Supply a question of 1–400 characters and a known demo role." });

    var evidence = Knowledge.Search(question, role, sources);
    if (model is null || evidence.Status != "answered")
        return Results.Ok(evidence);
    return Results.Ok(await Synthesis.Generate(localModel, model, question, evidence, http.RequestAborted));
});
await app.StartAsync();
Console.WriteLine("LAB_URL " + app.Urls.Single());
await app.WaitForShutdownAsync();

sealed record Ask(string? Question, string? Role);
