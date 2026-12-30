{{ if not (partial "is-draft.html" .) -}}
# {{ .Title }}

[Original article]({{ (.OutputFormats.Get "html").Permalink }}) · {{ .Date.Format "2006-01-02" }}

{{ partial "markdown-body.txt" . }}
{{ end -}}
