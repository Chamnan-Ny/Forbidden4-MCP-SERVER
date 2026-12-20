# Art Gallery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1A4C1BE0CFC1401`
> Repository: Dvd848/CTFs
> Original path: 2021_Shabak/Art_Gallery.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Art_Gallery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2021 Shabak
**Difficulty:** 

## Description

Pnina Terest applied for a job in the ISA. We asked her to implement a web-based art gallery to store all of ISA's best pictures. When Pnina submitted her finished work, we were disappointed to find out that she did not implement some of the features we requested. However, when we asked Pnina about this, she insisted that she'd implemented each and every feature and that we didn't look hard enough. Pnina is annoying. We decided not to recruit her.

## Concept

Pnina Terest applied for a job in the ISA. We asked her to implement a web-based art gallery to store all of ISA's best pictures. When Pnina submitted her finished work, we were disappointed to find out that she did not implement some of the features we requested. However, when we asked Pnina about this, she insisted that she'd implemented each and every feature and that we didn't look hard enough. Pnina is annoying. We decided not to recruit her.

## Objective

Reproduce the documented solution for Art Gallery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

curl, python, pwntools, file

## Phases

### exploitation: Solution:

We visit the attached link and arrive to a gallery website presenting photos from four different photographers: Fabio, Habier, Valery and Yelena: forest Warning: glob() expects parameter 1 to be a valid path, string given in /var/www/html/index.php on line 12 Warning: array_filter() expects parameter 1 to be array, null given in /var/www/html/index.php on line 12 Warning: Invalid argument supplied for foreach() in /var/www/html/index.php on line 12 aurora-borealis forest aurora-borealis forest a

Documented artifact:

                        
        
            
            
                aurora-borealis
            
        
                            
                        
        
            
            
                forest
            
        
                            

        

    

The main page allows the user to click one of the photographers names and see only their photos. It also has an "update post" which doesn't seem to do anything and a search box.

We'll concentrate on the search box which is the area that contains the vulnerability. The search box allows us to search for photos with a certain name. For example, by sea

**Expected:** What happens if we search for something a bit more problematic, such as a null byte?
...
If we search for `"../../*"`, we get:
...
We get lots of HTML comments, but no images are shown.

If we search for `"../../a*"`, we get:
...
We have several HTML comments, but no images are shown.

But if we search for `"../../q*"`, we get:
...
This script uses the glob pattern and HTML comment indicator to decide if a file or folder exist, and then tries to fetch it to decide if it's accessible. We consider resources that return a 403 error code as accessible since that's what folder usually return when accessed directly.

To get a list of (non-hidden) files and folders under the main folder, we call:
...
To make a long story short, we'll jump a few steps ahead and scan for files within the `files/Habier` folder:
...
We found an interesting file: `files/Habier/Habier%26Valery4ever_%23WEBISFUN.txt`. Let's fetch it:

### exploitation: Solution: (command 2)

We visit the attached link and arrive to a gallery website presenting photos from four different photographers: Fabio, Habier, Valery and Yelena: forest Warning: glob() expects parameter 1 to be a valid path, string given in /var/www/html/index.php on line 12 Warning: array_filter() expects parameter 1 to be array, null given in /var/www/html/index.php on line 12 Warning: Invalid argument supplied for foreach() in /var/www/html/index.php on line 12 aurora-borealis forest aurora-borealis forest a

Documented artifact:
The error messages from the application leak some details from the internal implementation. We see that `glob` is being used, which means that we can try to exploit directory traversal by searching for something like `http://art.shieldchallenges.com/?search=../`. This gives us the following interesting output:

**Expected:** What happens if we search for something a bit more problematic, such as a null byte?
...
If we search for `"../../*"`, we get:
...
We get lots of HTML comments, but no images are shown.

If we search for `"../../a*"`, we get:
...
We have several HTML comments, but no images are shown.

But if we search for `"../../q*"`, we get:
...
This script uses the glob pattern and HTML comment indicator to decide if a file or folder exist, and then tries to fetch it to decide if it's accessible. We consider resources that return a 403 error code as accessible since that's what folder usually return when accessed directly.

To get a list of (non-hidden) files and folders under the main folder, we call:
...
To make a long story short, we'll jump a few steps ahead and scan for files within the `files/Habier` folder:
...
We found an interesting file: `files/Habier/Habier%26Valery4ever_%23WEBISFUN.txt`. Let's fetch it:

### exploitation: Solution: (command 3)

We visit the attached link and arrive to a gallery website presenting photos from four different photographers: Fabio, Habier, Valery and Yelena: forest Warning: glob() expects parameter 1 to be a valid path, string given in /var/www/html/index.php on line 12 Warning: array_filter() expects parameter 1 to be array, null given in /var/www/html/index.php on line 12 Warning: Invalid argument supplied for foreach() in /var/www/html/index.php on line 12 aurora-borealis forest aurora-borealis forest a

Documented artifact:
We can see two interesting things here:

1. The output starts with an odd sequence of empty comments.
2. The application has appended our input (`"../"`) to each photographer directory and therefore returned multiple instances of photos residing directly in the `files` directory, since each time it has arrived to these files via a different path.

Since the application prepends a two-level photographer directory to our search path (e.g. `files/Yelena/`) if we want to start globbing the application directory, we need to start our search query with `../../`. Now let's try to throw in glob wildcards:

**Expected:** What happens if we search for something a bit more problematic, such as a null byte?
...
If we search for `"../../*"`, we get:
...
We get lots of HTML comments, but no images are shown.

If we search for `"../../a*"`, we get:
...
We have several HTML comments, but no images are shown.

But if we search for `"../../q*"`, we get:
...
This script uses the glob pattern and HTML comment indicator to decide if a file or folder exist, and then tries to fetch it to decide if it's accessible. We consider resources that return a 403 error code as accessible since that's what folder usually return when accessed directly.

To get a list of (non-hidden) files and folders under the main folder, we call:
...
To make a long story short, we'll jump a few steps ahead and scan for files within the `files/Habier` folder:
...
We found an interesting file: `files/Habier/Habier%26Valery4ever_%23WEBISFUN.txt`. Let's fetch it:

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Shabak/Art_Gallery.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Art_Gallery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
