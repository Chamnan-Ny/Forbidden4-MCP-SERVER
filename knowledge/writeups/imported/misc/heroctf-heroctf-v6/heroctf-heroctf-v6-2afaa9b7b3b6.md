# Ananke is not currently maintained and is seeking a new maintainer. If you're interested, drop an issue. Thanks!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-03EA31C7237F69A8`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Misc/LazySysAdmin_1/LazySysAdmin/src/themes/ananke/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/LazySysAdmin_1/LazySysAdmin/src/themes/ananke/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

The intent of this theme is to provide a solid starting place for Hugo sites with basic features and include best practices for performance, accessibility, and rapid development. DEMO Features Responsive Accessible Contact form Custom Robots.txt (changes values based on environment) Internal templates for meta data, google analytics, and DISQUS or COMMENTO comments RSS Discovery Table of Contents (must declare toc: true in post parameter) Stackbit configuration (Stackbit) Also includes examples of Hugo Features or Functions: Pagination (internal template) Taxonomies Archetypes Custom shortcode Related content Hugo built-in menu i18n with HUGO_ENV first after sort Site LanguageCode where Cont

## Concept

The intent of this theme is to provide a solid starting place for Hugo sites with basic features and include best practices for performance, accessibility, and rapid development. DEMO Features Responsive Accessible Contact form Custom Robots.txt (changes values based on environment) Internal templates for meta data, google analytics, and DISQUS or COMMENTO comments RSS Discovery Table of Contents (must declare toc: true in post parameter) Stackbit configuration (Stackbit) Also includes examples of Hugo Features or Functions: Pagination (internal template) Taxonomies Archetypes Custom shortcode Related content Hugo built-in menu i18n with HUGO_ENV first after sort Site LanguageCode where Cont

## Objective

Reproduce the documented solution for Ananke is not currently maintained and is seeking a new maintainer. If you're interested, drop an issue. Thanks! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- As Git Submodule
- Activate the contact form
- Read more link
- Social Follow + Share

## Tools

strings, file, git

## Phases

### analysis: As Git Submodule

Inside the folder of your Hugo site run:

```bash
git submodule add https://github.com/theNewDynamic/gohugo-theme-ananke.git themes/ananke
```

### analysis: Activate the contact form

This theme includes a shortcode for a contact form that you can add to any page (there is an example on the contact page in the exampleSite folder). One option is to use formspree.io as proxy to send the actual email. Each month, visitors can send you up to one thousand emails without incurring extra charges. Visit the Formspree site to get the "action" link and add it to your shortcode like this:

**Expected:** {{}}

### analysis: Read more link

The homepage and other areas of the site use a read more link on the element. You can customize the copy of this link to make it more descriptive with the parameter read_more_copy available as a site and front matter parameter.

Documented artifact:
# config.yaml
# Globally for all pages:
params:
  read_more_copy: Read more about this entry
# Just for french
languages:
  fr:
    name: Français
    weight: 2
    params:
       read_more_copy: En savoir plus à ce sujet

**Expected:** # content/posts/tower-bridge-london.md
  title: The Tower Bridge of London
  read_more_copy: Read more about this bridge

### analysis: Social Follow + Share

The theme automatically adds "Follow" link icons to the header and footer and "Share" link icons to pages unless disable_share parameter is set to true either on the site level (site params) or page level (front matter). Each built-in services sports a label, an icon and a color. In order to register a service to be used, user must add an ananke_socials parameter to its project configuration file and list them through it in the desired order. Each entry must bear a name*: It matches the built-in

Documented artifact:
params:
  ananke_socials:
  - name: twitter
    url: https://twitter.com/theNewDynamic
  - name: github
    url: https://github.com/theNewDynamic
  - name: mastodon
    url: https://social.example.com/@username
    rel: me noopener

### analysis: Social Follow + Share (command 2)

The theme automatically adds "Follow" link icons to the header and footer and "Share" link icons to pages unless disable_share parameter is set to true either on the site level (site params) or page level (front matter). Each built-in services sports a label, an icon and a color. In order to register a service to be used, user must add an ananke_socials parameter to its project configuration file and list them through it in the desired order. Each entry must bear a name*: It matches the built-in

Documented artifact:
params:
  ananke_socials:
  - name: twitter
    url: https://twitter.com/theNewDynamic
    label: TND Twitter
  - name: github
    url: https://github.com/theNewDynamic
    label: TND GitHub Account
    color: '#ff6800'

### analysis: Limit Follow or Share

If a user needs to control Share and Follow of a service, for example enabling "Share on Facebook" without having a Facebook Page to "follow", they can set follow: false one the registered service.

Documented artifact:
params:
  ananke_socials:
  - name: facebook
    label: Facebook
    follow: false
  - name: twitter
    url: https://twitter.com/theNewDynamic
    label: TND Twitter

### analysis: Update font or body classes

The theme is set, by default, to use a near-white background color and the "Avenir" or serif typeface. You can change these in your config file with the body_classes parameter, like this: which will give you a body class like this: note: The body_classes parameter will not change the font used in post content. To do this, you must use the post_content_classes parameter. You can find a list of available typefaces here. And a list of background colors here. _n.b. in future versions we will likely

Documented artifact:

**Expected:** [params]
  body_classes = "avenir bg-near-white"

### analysis: Custom CSS

WARNING: Pending resolution of this discussion, Custom CSS only works with Hugo Extended In order to complement the default CSS with your own, you can add custom css files to the project. 1. Just add a assets/ananke/css directory to your project and add the file(s) in it. 2. Register the files using the custom_css key in your site's parameter. The path referenced in the parameter should be relative to the assets/ananke/css folder. The css files will be added in their registered order to final ma

**Expected:** [params]
    custom_css = ["custom.css","special.css"]

### analysis: Logo

You can replace the title of your site in the top left corner of each page with your own logo. To do that put your own logo into the static directory of your website, and add the site_logo parameter to the site params in your config file. For example:

**Expected:** [params]
  site_logo = "img/logo.svg"

### analysis: Set Content Font Color

You can set the font color of the main content both globally and on individual pages: Globally: Set the text_color param in the config.toml file. Individual Page (prioritized over global): Set the text_color param in a page's markdown file front matter. note: The value of text_color must be a valid tachyons color class. A list can be found here.

**Expected:** [params]
  text_color = "green"

### analysis: Localize date format

Dates of blog posts and single pages are rendered with the default date format commonly used in the USA and Canada. It is possible to specify a different format. With hugo 0.87.0 and above, you can also use predefined layout, like :date_full, and it will output localized dates or times. See hugo's documentation of the time.Format function for more details.

**Expected:** [params]
  date_format = "2. January 2006"

### analysis: Using a canonical url

When you want to publish content that is already published on a different site. You need to reference a canonical url of the original content. By defining the canonicalUrl in the front matter definition the canonical url is set in the headers.

**Expected:** canonicalUrl: https://mydomain.com/path-to-the-oringinal-content/

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Misc/LazySysAdmin_1/LazySysAdmin/src/themes/ananke/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/LazySysAdmin_1/LazySysAdmin/src/themes/ananke/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
