# {{ .Title }}

{{ partial "markdown-body.txt" . }}
{{ if eq .Section "resume" }}
[Resume (Markdown)]({{ "resume/Harsh_Singh_Resume.md" | absURL }})
{{ end -}}
{{ with partial "markdown-posts.txt" . }}
## Writing

{{ . }}{{ end -}}
