# {{ .Title }}

{{ partial "markdown-body.txt" . }}

{{ range site.Sections.ByWeight -}}
## [{{ .Title }}]({{ (.OutputFormats.Get "markdown").Permalink }})

{{ partial "markdown-body.txt" . }}

{{ end -}}
[LinkedIn](https://www.linkedin.com/in/harshs08/) · [Resume (PDF)]({{ "resume/Harsh_Singh_Resume.pdf" | absURL }}) · [Resume (Markdown)]({{ "resume/Harsh_Singh_Resume.md" | absURL }}) · [GitHub](https://github.com/harshs08) · [RSS]({{ "feed.xml" | absURL }})
