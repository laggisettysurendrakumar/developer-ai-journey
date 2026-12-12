using System.Text.Json;
using System.Text.RegularExpressions;

sealed record PassageSource(string Id, string Title, HashSet<string> Roles, string[] Paragraphs);
sealed record Citation(string Id, string Title, string Path);
sealed record Reply(string Status, string Answer, Citation[] Sources, string Mode = "offline", string? Evidence = null);
static class Knowledge
{
    public static readonly HashSet<string> Roles = new(StringComparer.Ordinal) { "learner", "maintainer" };
    static readonly HashSet<string> Stop = new("a an and are as at can could do does for from how i in is it me of on or should tell that the to use was what when where which who why with would you your".Split(' '), StringComparer.Ordinal);

    public static PassageSource[] Load(string folder)
    {
        using var manifest = JsonDocument.Parse(File.ReadAllText(Path.Combine(folder, "manifest.json")));
        var loaded = new List<PassageSource>();
        var seen = new HashSet<string>(StringComparer.Ordinal);
        foreach (var row in manifest.RootElement.EnumerateArray())
        {
            var id = row.GetProperty("id").GetString()!;
            var roles = row.GetProperty("roles").EnumerateArray().Select(x => x.GetString()!).ToHashSet(StringComparer.Ordinal);
            if (!Regex.IsMatch(id, @"\A[a-z0-9-]+\z") || !seen.Add(id) || roles.Count == 0 || !roles.IsSubsetOf(Roles))
                throw new InvalidDataException("Invalid source ID or access policy.");
            var raw = File.ReadAllText(Path.Combine(folder, id + ".md")).Replace("\r\n", "\n", StringComparison.Ordinal);
            var newline = raw.IndexOf('\n');
            if (newline < 2 || !raw.StartsWith("# ", StringComparison.Ordinal) || string.IsNullOrWhiteSpace(raw[(newline + 1)..]))
                throw new InvalidDataException($"Expected a heading and body for {id}.");
            var parts = raw[(newline + 1)..].Trim().Split("\n\n")
                .Where(p => !string.IsNullOrWhiteSpace(p))
                .Select(p => Regex.Replace(p.Trim(), @"\s+", " ")).ToArray();
            loaded.Add(new(id, raw[2..newline], roles, parts));
        }
        return loaded.ToArray();
    }

    public static Reply Search(string question, string role, PassageSource[] sources)
    {
        var query = Terms(question);
        var unsupported = new Reply("unsupported", "I don't have enough matching evidence in the sample docs.", []);
        if (query.Count < 2) return unsupported;
        var matches = (
            from source in sources
            where source.Roles.Contains(role)
            from text in source.Paragraphs
            let score = Terms(source.Title + " " + text).Count(query.Contains)
            where score >= 2 && score * 2 >= query.Count
            select (Score: score, Source: source, Text: text)
        ).OrderByDescending(x => x.Score).Take(2).ToArray();
        if (matches.Length == 0) return unsupported;
        if (matches.Length > 1 && matches[0].Score == matches[1].Score)
            return new("ambiguous", "More than one passage matches. Can you ask a more specific question?", []);
        var best = matches[0];
        return new("answered", best.Text, [new(best.Source.Id, best.Source.Title, $"knowledge/{best.Source.Id}.md")]);
    }

    static HashSet<string> Terms(string text) => Regex.Matches(text.ToLowerInvariant(), "[a-z0-9]+")
        .Select(m => m.Value).Where(m => !Stop.Contains(m)).ToHashSet(StringComparer.Ordinal);
}
