# GORMiti

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D5C978D060B4EF0`
> Repository: BreizhCTF/breizhctf-2025
> Original path: web/gormiti/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/gormiti/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Public breizhctf 2025 write-up for GORMiti.

## Concept

Public breizhctf 2025 write-up for GORMiti.

## Objective

Reproduce the documented solution for GORMiti and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
location ~ ^/post/([0-9]+)$ {
    proxy_pass http://app:8080/post/$1;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection $http_connection;
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
router.GET("/search", func(c *gin.Context) {
		id := c.Query("id")
		if id == "" {
			c.String(http.StatusBadRequest, "Le paramètre 'id' est requis")
			return
		}
		safeID := Sanitize(id)
		var post Post
		if err := db.First(&post, safeID).Error; err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": err.Error()})
			return
		}
		c.JSON(http.StatusOK, post)
	})

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```golang
func Sanitize(input string) string {
	s := input
	s = strings.ReplaceAll(s, "'", "")
	s = strings.ReplaceAll(s, "\"", "\\\"")
	s = strings.ReplaceAll(s, ";", "")
	reOr := regexp.MustCompile(`(?i)or`)
	s = reOr.ReplaceAllString(s, "")
	reUnion := regexp.MustCompile(`(?i)union`)
	s = reUnion.ReplaceAllString(s, "")
	reSelect := regexp.MustCompile(`(?i)select`)
	s = reSelect.ReplaceAllString(s, "")
	reFrom := regexp.MustCompile(`(?i)from`)
	s = reFrom.ReplaceAllString(s, "")
	s = strings.ReplaceAll(s, "--", "")
	s = strings.ReplaceAll(s, "/*", "")
	s = strings.ReplaceAll(s, "*/", "")
	return s
}
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `web/gormiti/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/gormiti/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
