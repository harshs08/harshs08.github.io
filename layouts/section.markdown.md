# {{ .Title }}

{{ partial "markdown-body.txt" . }}
{{ with partial "markdown-posts.txt" . }}
## Writing

{{ . }}{{ end -}}
