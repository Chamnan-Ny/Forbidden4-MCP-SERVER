# Genericons

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-797A7710B50365B2`
> Repository: susers/Writeups
> Original path: AWD/RedHat-2018/web1/wp-content/themes/twentysixteen/genericons/README.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web1/wp-content/themes/twentysixteen/genericons/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

To use it, place the genericons folder in your stylesheet directory and enqueue the genericons.css file. Now you can create an icon like this: This will output a comment icon before every element with the class "my-icon". The content: '\f101'; part of this CSS is easily copied from the helper tool at http://genericons.com/, or example.html in the font directory. You can also use the bundled example.css if you'd rather insert the icons using HTML tags.

## Concept

To use it, place the genericons folder in your stylesheet directory and enqueue the genericons.css file. Now you can create an icon like this: This will output a comment icon before every element with the class "my-icon". The content: '\f101'; part of this CSS is easily copied from the helper tool at http://genericons.com/, or example.html in the font directory. You can also use the bundled example.css if you'd rather insert the icons using HTML tags.

## Objective

Reproduce the documented solution for Genericons and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Notes

## Tools

file

## Phases

### analysis: Usage

To use it, place the genericons folder in your stylesheet directory and enqueue the genericons.css file. Now you can create an icon like this: This will output a comment icon before every element with the class "my-icon". The content: '\f101'; part of this CSS is easily copied from the helper tool at http://genericons.com/, or example.html in the font directory. You can also use the bundled example.css if you'd rather insert the icons using HTML tags.

Documented artifact:
.my-icon:before {
	content: '\f101';
	font: normal 16px/1 'Genericons';
	display: inline-block;
	-webkit-font-smoothing: antialiased;
	-moz-osx-font-smoothing: grayscale;
}

**Expected:** output a comment icon before every element with the class "my-icon".

### analysis: Notes

Photoshop mockups The Genericons.ttf file can be placed in your system fonts folder and used Photoshop or other graphics apps if you like. If you're using Genericons in your Photoshop mockups, please remember to delete the old version of the font from Font Book, and grab the new one from the zip file. This also affects using it in your webdesigns: if you have an old version of the font installed locally, that's the font that'll be used in your website as well, so if you're missing icons, check f

Documented artifact:
@font-face {
	font-family: 'Genericons';
		src: url('Genericons.woff') format('woff'),
		url('Genericons.ttf') format('truetype'),
		url('Genericons.svg#genericonsregular') format('svg');
	font-weight: normal;
	font-style: normal;
}

**Expected:** show up if you're using the CSS property "text-rendering" set to "optimizeLegibility.

## Source

- Repository: `susers/Writeups`
- Path: `AWD/RedHat-2018/web1/wp-content/themes/twentysixteen/genericons/README.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web1/wp-content/themes/twentysixteen/genericons/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
