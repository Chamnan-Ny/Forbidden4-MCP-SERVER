# Petshop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CE47E4AB27D0DDD`
> Repository: Nautilus-Institute/quals-2025
> Original path: petshop/README.md
> Source: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/petshop/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Quals 2025
**Difficulty:** 

## Description

When updating the pet name, even invalid pet name is kept (bu the pet is immediately delisted). Delisted pets can still be selected! Description loading (when pet description is stored on the file system) allows directory traversal. Image name is extracted from the URL. Existing images are not overwritten, but the image path will be updated in Pet.image_path. The IPP implementation includes a backdoor (printer-is-diagnostic) that allows file listing of at least "/".

## Concept

When updating the pet name, even invalid pet name is kept (bu the pet is immediately delisted). Delisted pets can still be selected! Description loading (when pet description is stored on the file system) allows directory traversal. Image name is extracted from the URL. Existing images are not overwritten, but the image path will be updated in Pet.image_path. The IPP implementation includes a backdoor (printer-is-diagnostic) that allows file listing of at least "/".

## Objective

Reproduce the documented solution for Petshop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Dear customer, we appreciate your patience at the gate. Now please enjoy our
world-class pet listing and adoption service developed using the latest Web 4.0
and the newest data transmission technologies. We sincerely wish you a great
experience at our shop!

Unfortunately, our customer support only works on Mondays and Fridays, so our
pet shop is unattended today. Do not let your pets read `/flag` because there is
nothing interesting there (unless they read octets).

`nc petshop-rc6ocl7rn7o6g.shellweplayaga.me 1337`

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Dear customer, we are very upset at what your pets did earlier today. But we
still appreciate your business. So please find a reward for your beloved pet
somewhere in our shop.

This time it is no longer a file or anything on the file system.

... how about dumping the entire service?

`nc petshop-rc6ocl7rn7o6g.shellweplayaga.me 1337`

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Dear customer, have you said thank you once to our hard-working clerks? We
tried so hard creating a beautiful and welcoming pet shop for you, but you
keep ruining it!

However, we still appreciate your service, and we are offering a special
discount for you and your pet. The discount code is located at `/flag_XXXX`,
where `XXXX` is a unique random token that you will know when you see it.

Oh we almost forgot: our pet shop just moved!

`nc petshop-rc6ocl7rn7o6g.shellweplayaga.me 3337`

## Source

- Repository: `Nautilus-Institute/quals-2025`
- Path: `petshop/README.md`
- Commit: `94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d`
- URL: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/petshop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
