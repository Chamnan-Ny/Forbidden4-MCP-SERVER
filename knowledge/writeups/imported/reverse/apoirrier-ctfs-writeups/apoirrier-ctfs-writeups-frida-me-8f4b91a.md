# Frida Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D3B3D82A2097EB0`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Reverse/FridaMe.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/FridaMe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** BuildVersionCode="32" platformBuildVersionName="12">
**Difficulty:** 

## Description

On nous fournit une application APK. Je lance Android Studio pour avoir accès à un émulateur et explorer l'application rapidement. Après ouverture, je choisis l'option Profile or Debug APK et je sélectionne l'APK. Avec l'émulateur par défaut, je lance l'application. On nous demande un code PIN, je vais donc regarder comment ce code PIN est vérifié. Pour ce faire, j'ouvre l'APK avec le décompilateur jadx-gui. Le fichier Resources/AndroidManifest.xml permet de connaître l'activité principale: Je regarde donc l'activité de.hallebar.secretz.MainActivity: La fonction m20onCreate$lambda0 est en charge de vérifier notre code PIN: on voit qu'il doit faire moins de 8 caractères, et la fonction complicatedCheckerPleaseDontReverse est utilisée pour vérifier si le PIN est valide. Or, cette fonction vient de la bibliothèque compilée appelée avec System.loadLibrary("secretz");. On pourrait probablemen

## Concept

Reproduce the documented solution for Frida Me and recover the flag.

## Objective

Reproduce the documented solution for Frida Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Frida
- Frida (command 2)
- Solution
- Solution (command 2)

## Tools

radare2, jadx, frida

## Phases

### analysis: Frida

Pour ce faire, j'installe Frida sur ma machine avec pip install frida-tools. Il s'agit du client Frida, il va falloir maintenant installer le serveur Frida sur le téléphone. Pour ce faire, télécharger sur cette page la bonne version de Frida server (nommée frida-server-{version}-android-{arch}.xz où arch est l'architecture du téléphone). On peut ensuite l'extraire: Pour une raison étrange, je n'ai pas réussi à faire fonctionner Frida avec une version Android supérieure à 10. J'ai donc choisi un

```bash
unxz frida-server-{version}-android-{arch}.xz
mv frida-server-{version}-android-{arch} frida-server
```

### analysis: Frida (command 2)

Pour ce faire, j'installe Frida sur ma machine avec pip install frida-tools. Il s'agit du client Frida, il va falloir maintenant installer le serveur Frida sur le téléphone. Pour ce faire, télécharger sur cette page la bonne version de Frida server (nommée frida-server-{version}-android-{arch}.xz où arch est l'architecture du téléphone). On peut ensuite l'extraire: Pour une raison étrange, je n'ai pas réussi à faire fonctionner Frida avec une version Android supérieure à 10. J'ai donc choisi un

```bash
adb root
adb push frida-server /data/local/tmp
adb shell "chmod 755 /data/local/tmp/frida-server"
adb shell "/data/local/tmp/frida-server &"
```

### exploitation: Solution

Il s'agit maintenant de brute-forcer le code PIN. Pour ce faire, je vais écrire un script qui attends que l'activité principale soit chargée puis qui appelle la fonction de vérification avec tous les nombres de 0 à 100 000 000. Pour cela, j'écris le fichier frida.js: Je lance le code avec la commande: Le code bugue à partir de 1400000, je change donc la fréquence de mon affichage pour savoir quand est le premier nombre qui bloque. Il s'agit de 1474560, je le teste dans l'application. Flag: 404CT

```js
if (Java.available) {
    setTimeout(function() {
        Java.perform(function() {
            console.log("[ * ] Starting PIN Brute-force, please wait...");

            // Wait for MainActivity
            Java.choose("de.hallebar.secretz.MainActivity", {
                onMatch: function(instance) {
                    console.log("[ * ] Instance found in memory");
                    for (var i = 0; i < 100000000; i++) {
                        if (i % 100000 === 0)
                            console.log("Trying " + i);
                        if (instance.complicatedCheckerPleaseDontReverse(i) !== "Wrong password") {
                            console.log("Found! " + i);
                            break;
                        }
                    }
                },
                onComplete: function() {}
            });
        });
    }, 3000);
}
```

### exploitation: Solution (command 2)

Il s'agit maintenant de brute-forcer le code PIN. Pour ce faire, je vais écrire un script qui attends que l'activité principale soit chargée puis qui appelle la fonction de vérification avec tous les nombres de 0 à 100 000 000. Pour cela, j'écris le fichier frida.js: Je lance le code avec la commande: Le code bugue à partir de 1400000, je change donc la fréquence de mon affichage pour savoir quand est le premier nombre qui bloque. Il s'agit de 1474560, je le teste dans l'application. Flag: 404CT

```bash
frida -U -f de.hallebar.secretz -l frida.js
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Reverse/FridaMe.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/FridaMe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
