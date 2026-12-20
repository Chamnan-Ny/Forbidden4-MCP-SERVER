# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D62DC67692BC417`
> Repository: hackthebox/business-ctf-2025
> Original path: securecoding/DarkWire/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/DarkWire/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

DarkWire 14th April 2025 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Easy

## Concept

Enumerating the Java Source Code allows us to identify the following code snippet in PackageController.java: Observing further reveals critical details to the functionality of savePackage: The following logic unzips the Zip files: Using entry.getName() is not a proper method of unzipping files, since if then entry's name has traversal characters: .. then it intends to follow those characters. Not only does this apply for traversal characters but also for symbolic links. This will create the file and in turn such a file ../../../mal.sh, can be written outside the package name directory and possible overwrite sensitive information such as login information or if possible at enterprise level, d

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Java Source Code Analysis.
- Configuration Enumeration skills.

## Tools

python, file

## Phases

### analysis: Identifying the vulnerability

Enumerating the Java Source Code allows us to identify the following code snippet in PackageController.java: Observing further reveals critical details to the functionality of savePackage: The following logic unzips the Zip files: Using entry.getName() is not a proper method of unzipping files, since if then entry's name has traversal characters: .. then it intends to follow those characters. Not only does this apply for traversal characters but also for symbolic links. This will create the file

```java
@PostMapping("/upload")
    public String upload(@AuthenticationPrincipal CustomUserDetails userDetails,
                         @RequestParam String name,
                         @RequestParam String version,
                         @RequestParam String type,
                         @RequestParam String description,
                         @RequestParam MultipartFile file) throws IOException {
                        
        packageService.savePackage(name, version, type, description, file, userDetails.getUser());
        return "redirect:/manager/packages";
    }
```

**Expected:** @Override
    public void savePackage(String name, String version, String type, String description, MultipartFile file, User uploader) {
        try {
            if (!file.getOriginalFilename().endsWith(".zip")) {
                throw new IllegalArgumentException("Only ZIP files are allowed.");
            }

            try (ZipInputStream zis = new ZipInputStream(file.getInputStream())) {
                boolean valid = PackageValidator.validateStructure(zis, name);
                if (!valid) {
                    throw new IllegalArgumentException("Invalid ZIP structure. Required: " + name + "/MANIFEST.xml, README.md, and RESOURCES/");
                }
            }

            String filename = System.currentTimeMillis() + "_" + file.getOriginalFilename();
            Path tempZipPath = Paths.get(PACKAGE_DIR + filename);
            Files.write(tempZipPath, file.getBytes());
        
            ZipUtils.unzip(tempZipPath.toFile(), new File(PACKAGE_DIR));
        
        [SNI

### analysis: Identifying the vulnerability (command 2)

Enumerating the Java Source Code allows us to identify the following code snippet in PackageController.java: Observing further reveals critical details to the functionality of savePackage: The following logic unzips the Zip files: Using entry.getName() is not a proper method of unzipping files, since if then entry's name has traversal characters: .. then it intends to follow those characters. Not only does this apply for traversal characters but also for symbolic links. This will create the file

```java
.requestMatchers("/manager/packages", "/manager/upload-package", "/manager/upload-package/**").hasRole("MANAGER")
```

**Expected:** @Override
    public void savePackage(String name, String version, String type, String description, MultipartFile file, User uploader) {
        try {
            if (!file.getOriginalFilename().endsWith(".zip")) {
                throw new IllegalArgumentException("Only ZIP files are allowed.");
            }

            try (ZipInputStream zis = new ZipInputStream(file.getInputStream())) {
                boolean valid = PackageValidator.validateStructure(zis, name);
                if (!valid) {
                    throw new IllegalArgumentException("Invalid ZIP structure. Required: " + name + "/MANIFEST.xml, README.md, and RESOURCES/");
                }
            }

            String filename = System.currentTimeMillis() + "_" + file.getOriginalFilename();
            Path tempZipPath = Paths.get(PACKAGE_DIR + filename);
            Files.write(tempZipPath, file.getBytes());
        
            ZipUtils.unzip(tempZipPath.toFile(), new File(PACKAGE_DIR));
        
        [SNI

### analysis: Identifying the vulnerability (command 3)

Enumerating the Java Source Code allows us to identify the following code snippet in PackageController.java: Observing further reveals critical details to the functionality of savePackage: The following logic unzips the Zip files: Using entry.getName() is not a proper method of unzipping files, since if then entry's name has traversal characters: .. then it intends to follow those characters. Not only does this apply for traversal characters but also for symbolic links. This will create the file

```java
public static void unzip(File zipFile, File outputDir) throws IOException {
    String outputPath = RandomPrefix();

    try (ZipInputStream zis = new ZipInputStream(new FileInputStream(zipFile))) {
        ZipEntry entry;

        while ((entry = zis.getNextEntry()) != null) {
            File outFile = new File(outputDir, outputPath + "/" + entry.getName());
            
            if (entry.isDirectory()) {
                outFile.mkdirs();
            } else {
                outFile.getParentFile().mkdirs();
                try (FileOutputStream fos = new FileOutputStream(outFile)) {
                    byte[] buffer = new byte[1024];
                    int len;
                    while ((len = zis.read(buffer)) > 0) {
                        fos.write(buffer, 0, len);
                    }
                }
            }
        }
    }
}
```

**Expected:** @Override
    public void savePackage(String name, String version, String type, String description, MultipartFile file, User uploader) {
        try {
            if (!file.getOriginalFilename().endsWith(".zip")) {
                throw new IllegalArgumentException("Only ZIP files are allowed.");
            }

            try (ZipInputStream zis = new ZipInputStream(file.getInputStream())) {
                boolean valid = PackageValidator.validateStructure(zis, name);
                if (!valid) {
                    throw new IllegalArgumentException("Invalid ZIP structure. Required: " + name + "/MANIFEST.xml, README.md, and RESOURCES/");
                }
            }

            String filename = System.currentTimeMillis() + "_" + file.getOriginalFilename();
            Path tempZipPath = Paths.get(PACKAGE_DIR + filename);
            Files.write(tempZipPath, file.getBytes());
        
            ZipUtils.unzip(tempZipPath.toFile(), new File(PACKAGE_DIR));
        
        [SNI

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `securecoding/DarkWire/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/DarkWire/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
