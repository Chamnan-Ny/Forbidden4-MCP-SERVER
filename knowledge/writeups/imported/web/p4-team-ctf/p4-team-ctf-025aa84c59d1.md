# entry form web 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29737B03A04F6E31`
> Repository: p4-team/ctf
> Original path: 2015-12-05-seccon/entry_form_web_100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/entry_form_web_100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2015 12 05 Seccon
**Difficulty:** 

## Description

Entry form (Web/Network, 100p) PL ENG Formularz pod podanym linkiem pozwalał nam na podanie adresu e-mail oraz nazwy użytkownika. Po wysłaniu podziękował nam za podanie informacji, ale w rzeczywistości niczego nie wysyłał. Krótka zabawa z modyfikacją wartości niczego nam nie dała więc postanowiliśmy się rozejrzeć. Okazało się, że serwer webowy ma włączone listowanie i pod http://entryform.pwn.seccon.jp/ znaleźliśmy dodatkowo katalog SECRETS oraz plik register.cgi_bak. Pierwszy katalog nie był dostępny, ale drugi z plików dał nam kod źródłowy naszego formularza. Najciekawsza część wyglądała następująco: Jest to skrypt w Perlu, w którym od razu rzuca się w oczy możliwość wywołania własnego polecenia zawierając go w parametrze mail. Potwierdza nam to wysłanie ';ls -la;'. Według kodu źródłowego flagę mamy znaleźć w pliku log. Niestety wygląda na to, że skrypt perlowy nie ma praw do jego odcz

## Concept

Entry form (Web/Network, 100p) PL ENG Formularz pod podanym linkiem pozwalał nam na podanie adresu e-mail oraz nazwy użytkownika. Po wysłaniu podziękował nam za podanie informacji, ale w rzeczywistości niczego nie wysyłał. Krótka zabawa z modyfikacją wartości niczego nam nie dała więc postanowiliśmy się rozejrzeć. Okazało się, że serwer webowy ma włączone listowanie i pod http://entryform.pwn.seccon.jp/ znaleźliśmy dodatkowo katalog SECRETS oraz plik register.cgi_bak. Pierwszy katalog nie był dostępny, ale drugi z plików dał nam kod źródłowy naszego formularza. Najciekawsza część wyglądała następująco: Jest to skrypt w Perlu, w którym od razu rzuca się w oczy możliwość wywołania własnego polecenia zawierając go w parametrze mail. Potwierdza nam to wysłanie ';ls -la;'. Według kodu źródłowego flagę mamy znaleźć w pliku log. Niestety wygląda na to, że skrypt perlowy nie ma praw do jego odcz

## Objective

Reproduce the documented solution for entry form web 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version

## Tools

file

## Phases

### analysis: ENG version

Opening the provided link gave us a form asking for an e-mail and a username. After submitting it displayed a thank you message, but didn't really sent us anything. After some time playing with the values we decided to look around. It turned out that the webserver had listing enabled and going to http://entryform.pwn.seccon.jp/ gave us a SECRETS directory and a register.cgi_bak file. The former wasn't available, but the latter file gave us a source code of our form. The most interesing part was

```perl
if($q->param("mail") ne '' && $q->param("name") ne '') {
  open(SH, "|/usr/sbin/sendmail -bm '".$q->param("mail")."'");
  print SH "From: keigo.yamazaki\@seccon.jp\nTo: ".$q->param("mail")."\nSubject: from SECCON Entry Form\n\nWe received your entry.\n";
  close(SH);

  open(LOG, ">>log"); ### param("mail")."\t".$q->param("name")."\n";
  close(LOG);

  print "Your entry was sent. Go Back";
  exit;
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-05-seccon/entry_form_web_100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/entry_form_web_100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
