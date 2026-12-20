# RARO

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D270C69D05C2EF6D`
> Repository: apoirrier/CTFs-writeups
> Original path: AwesomeCTF2020/Web/RARO.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Web/RARO.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** AwesomeCTF 2020
**Difficulty:** 

## Description

Having access to the site's source would be really useful, but we don't know how we could get it. All we know is that the site runs python. From the main source page, we see a link for the css file using the endpoint /static?f=. So let's use it to display the source. I try app.py and main.py (http://{target_ip}:58639/static?f=main.py ). The latter works and gives me the flag. Flag:

## Concept

Reproduce the documented solution for RARO and recover the flag.

## Objective

Reproduce the documented solution for RARO and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Entrypoint
- Vandalism
- Vandalism (command 2)
- Vandalism (command 3)

## Tools

python, file

## Phases

### analysis: Entrypoint

Sadly it looks like there wasn't much to see in the python source. We suspect we may be able to login to the site using backup credentials, but we're not sure where they might be. Encase the password you find in <REDACTED_FLAG>'s go there using the same trick as before: http://{target_ip}:58639/static?f=backup.txt Flag: 

Documented artifact:
develop    developerBackupCode4321

Make sure to log out after using!

TODO: Setup a new password manager for this

**Expected:** we see that backup credentials are stored in backup.

### analysis: Vandalism

That admin panel was awfully bare. There must be some other page, but we've no idea where it is. Just to clarify, <REDACTED_FLAG>'s not the actual flag. Now that I'm admin, I tried a lot of browsing to find the admin panel page. I finally found it in the headers when logging in as admin: So I connect to /adminPortal and I get the following page: with the following source: Well, there is a strange hidden text. I copy paste it in a text file, and I see tha

Documented artifact:

    
        
        
        

        Login
    

    
        
        
 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

          _____                    _____                    _____                _____                    _____
         /\    \                  /\    \                  /\    \              /\    \                  /\    \
        /::\    \                /::\    \                /::\    \            /::\    \                /::\    \
       /::::\    \              /::::\    \              /::::\    \           \:::\    \              /::::\    \
      /::::::\    \            /::::::\    \            /::::::\    \           \:::\    \            /::::::\    \
     /:::/\:::\    \          /:::/\:::\    \          /:::/\:::\    \           \:::\    \          /:::/\:::\    \
    /:::/

### analysis: Vandalism (command 2)

That admin panel was awfully bare. There must be some other page, but we've no idea where it is. Just to clarify, <REDACTED_FLAG>'s not the actual flag. Now that I'm admin, I tried a lot of browsing to find the admin panel page. I finally found it in the headers when logging in as admin: So I connect to /adminPortal and I get the following page: with the following source: Well, there is a strange hidden text. I copy paste it in a text file, and I see tha

```python
x = open("strange.txt", "r").read()
for c in x:
    if c in "abcdefghijklmnopqrstuvwxyz0123456789_{}ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print(c, end="")
```

### analysis: Vandalism (command 3)

That admin panel was awfully bare. There must be some other page, but we've no idea where it is. Just to clarify, <REDACTED_FLAG>'s not the actual flag. Now that I'm admin, I tried a lot of browsing to find the admin panel page. I finally found it in the headers when logging in as admin: So I connect to /adminPortal and I get the following page: with the following source: Well, there is a strange hidden text. I copy paste it in a text file, and I see tha

Documented artifact:
LoremipsumdolorsitametconsecteturadipiscingelitDuistinciduntuturnasedvehiculaNuncportaligulaegetleoposuerevelblanditanteiaculisEtiameteratnequePellentesquealiquetvelitmagnasitametconsecteturduifringillaidSednonmassaauctorlaoreetmassaidplaceratsemProinneceliteurisusdignissimvestibulumeuaccumsannisiVivamusvitaemaurisatmigravidaluctusEtiamimperdietliberoutnullavehiculaeleifendVestibulumsitametipsumnisiNamnecleolaciniafeugiatsemnecmolestiequamVestibulumquamjustosuscipitsednisiinmolestiecondimentumestNunccursussagittisnibhconvalliseuismodnisipulvinaratInconsequatnislidodioconsequatpretiumQuisqueeteratinleoefficiturfaucibusPellentesquevelgravidaenimsedpulvinartortorNullammalesuadadignissimligulasitametdignissimEtiamutexquamDonecgravidarisusodioafringillaturpisportautSedacrisusinloremtempussodalesDuisaliquampellentesquemolestieInhachabitasseplateadictumstSuspendissenonrisusutloremullamcorpermalesuadaegetaliberoAliquammassaloremhendreritinfeugiatsitametconsecteturquisnis

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AwesomeCTF2020/Web/RARO.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Web/RARO.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
