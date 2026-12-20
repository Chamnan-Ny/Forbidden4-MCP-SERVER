# Yoo dev friend, you'll need this

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-656F8BCDA1F28F22`
> Repository: BreizhCTF/breizhctf-2025
> Original path: web/phpguru/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/phpguru/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

En lisant le code source, on se rend compte que le challenge est décomposé en 3 étapes successives. Etant donné que le nom du flag est généré aléatoirement au démarrage de chaque conteneur (entrypoint.sh), il nous faudra : lister les fichiers et les lires ou : obtenir une éxecution de code sur le serveur Nous avons 2 services en écoute sur le conteneur (entrypoint.sh), un serveur HTTP listant les fichiers à la racine en écoute sur 127.0.0.1 ainsi qu'un sevice apache qui héberge le code de notre application.

## Concept

En lisant le code source, on se rend compte que le challenge est décomposé en 3 étapes successives. Etant donné que le nom du flag est généré aléatoirement au démarrage de chaque conteneur (entrypoint.sh), il nous faudra : lister les fichiers et les lires ou : obtenir une éxecution de code sur le serveur Nous avons 2 services en écoute sur le conteneur (entrypoint.sh), un serveur HTTP listant les fichiers à la racine en écoute sur 127.0.0.1 ainsi qu'un sevice apache qui héberge le code de notre application.

## Objective

Reproduce the documented solution for Yoo dev friend, you'll need this and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyse préléminaire
- Activer le mode de débug
- Provoquer une erreur
- Provoquer une erreur (command 2)

## Tools

file, docker

## Phases

### analysis: Analyse préléminaire

La première étape demande à l'utilisateur un mot de passe généré aléatoire au démarrage du conteneur et passé en variable d'environnement à l'application au démarrage d'apache. Il y a ici 2 choses intéressantes à voir dans le code source : login.php lib/error.php print_r($GLOBALS); echo "

**Expected:** php

include "lib/global.php";
include "lib/error.php";

if ($_SESSION["loggedin"] === true){
 header("Location: private.php");
 exit();
}

if (!getenv("PASSWORD")) {
 die('
...
php

$DEBUG = 0;

function errorHandler($errno, $errstr, $errfile, $errline) {
 echo '

### analysis: Activer le mode de débug

La première étape fait appel à lib/error.php pour gérer les erreurs de l'applicatif. Si le mode de debug est activé alors les variables globales de l'application sont affichées à l'utilisateur. Le mot de passe est contenu dans une variable globale : Dans notre contexte, par défaut le mode de débug est désactivé. Cependant, afin de récupérer les paramètres GET directement dans des variables, le code source utilise extract(). L'usage d'extract() sur une entrée utilisateur est non sécurisé car il p

```php
$PASSWORD = <REDACTED_SECRET>"PASSWORD");
```

### analysis: Provoquer une erreur

Nous pouvons maintenant activer le mode de débug, il reste à : provoquer une erreur. Sans erreur, la fonction errorHandler() ne sera pas appelée et il ne sera pas possible d'utiliser le mode de débug correctement. Le code PHP correspondant à login.php est très minimaliste, il est difficile de provoquer une erreur, quoi qu'il en soit, nous remarquons qu'à la fin un Header contenant le numéro du jeu est envoyé au navigateur HTTP. Par défaut, sur l'image Docker php:8.3-apache la remontée d'erreurs

Documented artifact:
**Warning**

: session_start(): Session cannot be started after headers have already been sent in

**/var/www/html/lib/global.php**

on line

**3**

**Expected:** HTTP/1.1 200 OK
Date: Thu, 27 Feb 2025 10:11:12 GMT
Server: Apache/2.4.62 (Debian)
X-Powered-By: PHP/8.3.17
Vary: Accept-Encoding
Content-Encoding: gzip
Content-Length: 930
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/html; charset=UTF-8

### analysis: Provoquer une erreur (command 2)

Nous pouvons maintenant activer le mode de débug, il reste à : provoquer une erreur. Sans erreur, la fonction errorHandler() ne sera pas appelée et il ne sera pas possible d'utiliser le mode de débug correctement. Le code PHP correspondant à login.php est très minimaliste, il est difficile de provoquer une erreur, quoi qu'il en soit, nous remarquons qu'à la fin un Header contenant le numéro du jeu est envoyé au navigateur HTTP. Par défaut, sur l'image Docker php:8.3-apache la remontée d'erreurs

Documented artifact:
http://localhost:8005/login.php?DEBUG=1&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&a&

**Expected:** HTTP/1.1 200 OK
Date: Thu, 27 Feb 2025 10:11:12 GMT
Server: Apache/2.4.62 (Debian)
X-Powered-By: PHP/8.3.17
Vary: Accept-Encoding
Content-Encoding: gzip
Content-Length: 930
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/html; charset=UTF-8

### analysis: Step 2

La seconde étape demande à l'utilisateur d'entrer l'année courante, cependant quelques "protections" sont en place : game.php Le code vérifie que le dernier digit de la date entrée n'est pas le même que l'année en cours, que l'entrée est bien numérique, mais aussi que l'année entrée correspond bien à l'année en cours. La dernière comparaison étant bloquée par la première, il n'est pas possible d'entrer exactement l'année en cours. Nous remarquons que l'année entrée par l'utilisateur est 'castée'

Documented artifact:
$year_int = (int) $year;

**Expected:** $date = new DateTime();
$today_date = $date->format('d-m-Y');
$real_year = (int) date("Y");
$real_year_last_digit = $real_year % 10;
$message = "";
$alert_type = "";

if (isset($_GET["year"])) {
 $year = $_GET["year"];
 $year_int = (int) $year;

 if (str_contains($year, (string) $real_year_last_digit)) {
 $message = "L'année ne peut contenir le chiffre " . $real_year_last_digit . ".";
 $alert_type = "danger";
 } elseif (!is_numeric($year)) {
 $message = "Une année devrait être un nombre, un peu d'effort...";
 $alert_type = "warning";
 } elseif ($year_int === $real_year) {
 $_SESSION["gamecompleted"] = true;
 $message = "🎉 Bravo ! Vous pouvez accéder à l'étape suivante

[ici](index.php)

.";
 $alert_type = "success";
 } else {
 $message = "❌ Non, ce n'est pas ça. Réessayez !";
 $alert_type = "danger";
 }
}

### analysis: Step 3

La 3ème et dernière étape est une bibliothèque de poèmes depuis laquelle il est possible de choisir un poème pour le lire : Le poème choisi par l'utilisateur est récupéré via un paramètre GET, puis il lui est renvoyé depuis le répertoire où sont les poèmes. Dans le cas où l'utilisateur entre un poème qui ne serait pas valide, une fonction 'sanitize' lib/security.php est appelée pour traiter l'entrée utilisateur. Le wrapper http:// est utilisable au travers de fopen(), ce qui permet normalement d

```php
function sanitize($input) {
 $input = strtolower(urldecode($input));
 
 $WRAPPERS_BLACKLIST = array(
 "file://",
 "ftp://",
 "glob://",
 "phar://",
 "ssh2://",
 "rar://", 
 );
 
 foreach ($WRAPPERS_BLACKLIST as $wrapper) {
 if (str_contains($input, $wrapper)) {
 return "poems/invalid.txt";
 }
 }

 if (str_contains($input, "..")) {
 return "poems/invalid.txt";
 }

 if (filter_var($input, FILTER_VALIDATE_URL)) {
 $url = parse_url($input);
 $ip = gethostbyname($url['host']);
 if (filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE)) {
 if (isset($url['port'])) {
 return $url['scheme'] . "://" . $ip . ":" . $url['port'] . $url['path'];
 } else {
 return $url['scheme'] . "://" . $ip . $url['path'];
 }
 }
 }

 return "poems/invalid.txt";
```

### analysis: Step 3 (command 2)

La 3ème et dernière étape est une bibliothèque de poèmes depuis laquelle il est possible de choisir un poème pour le lire : Le poème choisi par l'utilisateur est récupéré via un paramètre GET, puis il lui est renvoyé depuis le répertoire où sont les poèmes. Dans le cas où l'utilisateur entre un poème qui ne serait pas valide, une fonction 'sanitize' lib/security.php est appelée pour traiter l'entrée utilisateur. Le wrapper http:// est utilisable au travers de fopen(), ce qui permet normalement d

Documented artifact:
:80 {
 redir http://127.0.0.1:8000{uri}
}

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `web/phpguru/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/phpguru/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
