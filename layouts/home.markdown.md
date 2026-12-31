# {{ .Title }}

{{ partial "markdown-body.txt" . }}

{{ range site.Sections.ByWeight -}}
## [{{ .Title }}]({{ (.OutputFormats.Get "markdown").Permalink }})

{{ partial "markdown-body.txt" . }}
{{ if eq .Section "resume" }}
[Resume (Markdown)]({{ "resume/Harsh_Singh_Resume.md" | absURL }})
{{ end }}
{{ end -}}
[LinkedIn](https://www.linkedin.com/in/harshs08/) · [GitHub](https://github.com/harshs08) · [RSS]({{ "feed.xml" | absURL }})
