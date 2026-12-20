# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7F7F5DEBA7EA6CC`
> Repository: hackthebox/business-ctf-2025
> Original path: securecoding/atomic_protocol/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/atomic_protocol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Atomic Protocol 2nd May 2025 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Medium

## Concept

Security during upload of documents is a common issue, and is often overlooked. Assuming validating the document's extension is enough is a rookie mistake but is effective in some cases. Such include web shells and other malicious files. Let us look at the vulnerable code: By spoofing the file extension to match a PDF extension, we can upload any file content we want, and the application will accept it. This alone does not pose a threat, but most high-value bugs begin with a simple issue.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Golang Source Code Analysis.
- Configuration Enumeration skills.
- Vulnerability Identification skills.
- Patience.

## Tools

python, strings, file

## Phases

### analysis: Vulnerability 2: Race Condition

A race condition is a logical bug that occurs when two processes or threads access a shared resource concurrently, and the outcome depends on the timing of the access. The race condition implemented within the web application is something that can be clearly seen. It is intentionally made that way due to the difficulty of the challenge, but there are extreme cases of race conditions that could have been implemented instead making the challenge a lot more difficult. Let us look at the vulnerable

```go
func (ks *KeyService) LoadUserPrivateKey(ctx context.Context, userID uint) (*rsa.PrivateKey, error) {
	shouldDelay, _ := ctx.Value("delay_key_loading").(bool)

	var shares []models.KeyShare
	if err := ks.db.Where("status = ?", "ACTIVE").Find(&shares).Error; err != nil {
		return nil, fmt.Errorf("failed to fetch key shares, %w", err)
	}

	if len(shares) == 0 {
		return nil, ErrKeyNotFound
	}

	resultChan := make(chan *models.KeyShare, len(shares))
	matchingShares := 0

	for _, share := range shares {
		ks.keyCache.set(int(userID), share.EncryptedShare)

		if share.UserID == userID {
			matchingShares++
			go func(s models.KeyShare) {
				ks.logger.Info("Decrypting share for user",
					zap.Uint("user_id", s.UserID),
					zap.Bool("delayed_loading", shouldDelay))
				resultChan <- &s
			}(share)
			break
		}

		if shouldDelay {
			time.Sleep(3 * time.Second)
		}
	}

	if matchingShares == 0 {
		return nil, ErrKeyNotFound
	}

	select {
	case s := <-resultChan:
		return ks.parsePrivateKey(s.EncryptedShare, userID)
	case <-time.After(5 * time.Second):
		return nil, fmt.Errorf("key share load timed out")
	}
}

...
func (ks *KeyService) UsePrivateKey(userID int) (*rsa.PrivateKey, error) {
	if share, exists := ks.keyCache.get(userID); exists {
		return ks.parsePrivateKey(share, uint(userID))
	}

	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()

	ks.logger.Info("Loading user private key from database ...", zap.Int("user_id", userID))
	priv, err := ks.LoadUserPrivateKey(ctx, uint(userID))
	if err != nil {
		return nil, err
	}

	return priv, nil
}
```

### analysis: Vulnerability 2: Race Condition (command 2)

A race condition is a logical bug that occurs when two processes or threads access a shared resource concurrently, and the outcome depends on the timing of the access. The race condition implemented within the web application is something that can be clearly seen. It is intentionally made that way due to the difficulty of the challenge, but there are extreme cases of race conditions that could have been implemented instead making the challenge a lot more difficult. Let us look at the vulnerable

```go
func (ks *KeyService) LoadUserPrivateKey(ctx context.Context, userID uint) (*rsa.PrivateKey, error) {
	shouldDelay, _ := ctx.Value("delay_key_loading").(bool)

	var shares []models.KeyShare
	if err := ks.db.Where("status = ?", "ACTIVE").Find(&shares).Error; err != nil {
		return nil, fmt.Errorf("failed to fetch key shares, %w", err)
	}

	if len(shares) == 0 {
		return nil, ErrKeyNotFound
	}

	resultChan := make(chan *models.KeyShare, len(shares))
	matchingShares := 0

	for _, share := range shares {
		ks.keyCache.set(int(userID), share.EncryptedShare)

		if share.UserID == userID {
			matchingShares++
			go func(s models.KeyShare) {
				ks.logger.Info("Decrypting share for user",
					zap.Uint("user_id", s.UserID),
					zap.Bool("delayed_loading", shouldDelay))
				resultChan <- &s
			}(share)
			break
		}

		if shouldDelay {
			time.Sleep(3 * time.Second)
		}
	}
	...
```

### exploitation: Vulnerability 1: Upload Bypass

Well, the solution is simple. We need to validate the magic bytes of the file. Since we are using a hashing scheme, validating the magic bytes breaks the syntax required to bypass the certificate check. That way, we can prevent the certificate from having a valid signature. The only thing that makes this more secure is that we sign the hash of the file, and not the file itself. Since hash(es) are unique (under no hash collision), we can prevent the certificate from having a valid signature.

```go
// Validate PDF magic bytes
func (h *DocumentHandler) UploadDocument(c *gin.Context) {
	username := c.GetString("username")
	userID, _ := c.Get("userID")
	userIDUint := uint(userID.(int))

	title := c.PostForm("title")
	classification := c.PostForm("classification")

	fileHeader, err := c.FormFile("file")
	if err != nil {
		c.HTML(http.StatusBadRequest, "documents/upload.html", gin.H{
			"title":   "Upload Document",
			"User":    username,
			"message": "Please choose a file to upload",
			"error":   true,
		})
		return
	}

	// Enforce PDF extension
	if ext := strings.ToLower(filepath.Ext(fileHeader.Filename)); ext != ".pdf" {
		c.HTML(http.StatusBadRequest, "documents/upload.html", gin.H{
			"title":   "Upload Document",
			"User":    username,
			"message": "Only PDF files are allowed",
			"error":   true,
		})
		return
	}

	f, err := fileHeader.Open()
	if err != nil {
		h.logger.Error("open uploaded file failed", zap.Error(err))
		c.AbortWithStatus(http.StatusInternalServerError)
		return
	}
	defer f.Close()
    ...
	// Validate PDF magic bytes
	buf := make([]byte, 4)
	if _, err := f.Read(buf); err != nil {
		h.logger.Error("read file header failed", zap.Error(err))
		c.HTML(http.StatusBadRequest, "documents/upload.html", gin.H{
			"title":   "Upload Document",
			"User":    username,
			"message": "Could not validate PDF header",
			"error":   true,
		})
		return
	}
	if string(buf) != "%PDF" {
		c.HTML(http.StatusBadRequest, "documents/upload.html", gin.H{
			"title":   "Upload Document",
			"User":    username,
			"message": "File does not appear to be a valid PDF",
			"error":   true,
		})
		return
	}

	// Upload the document
	docID, err := h.documentService.UploadDocument(c.Request.Context(), userID.(int), title, classification, content)
	if err != nil {
		h.logger.Error("save document failed", zap.Error(err))
		c.HTML(http.StatusInternalServerError, "root/error.html", gin.H{
			"message": "Could not save document",
			"User":    username,
			"Title":   "Error",
		})
		return
	}
	...
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `securecoding/atomic_protocol/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/atomic_protocol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
