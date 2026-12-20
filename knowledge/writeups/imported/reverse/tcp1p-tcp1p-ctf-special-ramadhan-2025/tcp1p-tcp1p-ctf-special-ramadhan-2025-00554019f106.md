# native lib

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-345534EA450CBD73`
> Repository: TCP1P/TCP1P-CTF-Special-Ramadhan-2025
> Original path: Reverse/ffiishy/src/fishy/app/src/main/cpp/native-lib.c
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Reverse/ffiishy/src/fishy/app/src/main/cpp/native-lib.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** TCP 1 P CTF Special Ramadhan 2025
**Difficulty:** 

## Description

include  include  include  include  include  define LOG_TAG "NativeCode" define LOGD(...) __android_log_print(ANDROID_LOG_DEBUG, LOG_TAG, __VA_ARGS__)

## Concept

include  include  include  include  include  define LOG_TAG "NativeCode" define LOGD(...) __android_log_print(ANDROID_LOG_DEBUG, LOG_TAG, __VA_ARGS__)

## Objective

Use the documented native lib script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- native lib
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  define LOG_TAG "NativeCode" define LOGD(...) __android_log_print(ANDROID_LOG_DEBUG, LOG_TAG, __VA_ARGS__)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: native lib

Run the documented native lib script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define LOG_TAG "NativeCode"
#define LOGD(...) __android_log_print(ANDROID_LOG_DEBUG, LOG_TAG, __VA_ARGS__)

char *sanitizeString(const char *input)
{
  static char sanitized[1024];
  int i, j = 0;
  for (i = 0; input[i] != '\0'; ++i)
  {
    sanitized[j++] = (input[i] >= 32 && input[i] GetObjectClass(env, thiz);
  jmethodID methodId = (*env)->GetMethodID(env, cls, method, "(Ljava/lang/String;I)Ljava/lang/String;");

  if (methodId == NULL)
  {
    (*env)->ExceptionClear(env);

    jclass contextClass = (*env)->GetObjectClass(env, context);
    jmethodID getResourcesMethod = (*env)->GetMethodID(env, contextClass, "getResources", "()Landroid/content/res/Resources;");
    jobject resourcesObj = (*env)->CallObjectMethod(env, context, getResourcesMethod);

    jclass resourcesClass = (*env)->GetObjectClass(env, resourcesObj);
    jmethodID getIdentifierMethod = (*env)->GetMethodID(env, resourcesClass, "getIdentifier", "(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)I");

    jint flagId = (*env)->CallIntMethod(env, resourcesObj, getIdentifierMethod, (*env)->NewStringUTF(env, "flag"), (*env)->NewStringUTF(env, "string"), (*env)->NewStringUTF(env, "com.something.fishy"));
    jmethodID getStringMethod = (*env)->GetMethodID(env, resourcesClass, "getString", "(I)Ljava/lang/String;");

    jstring fakeflag = (jstring)(*env)->CallObjectMethod(env, resourcesObj, getStringMethod, flagId);

    const char *fakeflagchars = (*env)->GetStringUTFChars(env, fakeflag, NULL);
    const char *calcresultchars = (*env)->GetStringUTFChars(env, input, NULL);

    if (strcmp(calcresultchars, "133713371337") != 0)
    {
      return (*env)->NewStringUTF(env, "wrong");
    }

    jclass clazz = (*env)->GetObjectClass(env, thiz);
    jfieldID bindingField = (*env)->GetFieldID(env, clazz, "binding", "Lcom/something/fishy/databinding/ActivityMainBinding;");
    jobject bindingObject = (*env)->GetObjectField(env, thiz, bindingField);

    jclass bindingClass = (*env)->GetObjectClass(env, bindingObject);

    jfieldID edittField = (*env)->GetFieldID(env, bindingClass, "editt", "Landroid/widget/EditText;");
    jobject editTextObject = (*env)->GetObjectField(env, bindingObject, edittField);

    jclass editTextClass = (*env)->GetObjectClass(env, editTextObject);

    jmethodID getTextMethod = (*env)->GetMethodID(env, editTextClass, "getText", "()Landroid/text/Editable;");
    jobject editableObject = (*env)->CallObjectMethod(env, editTextObject, getTextMethod);

    jclass editableClass = (*env)->GetObjectClass(env, editableObject);
    jmethodID toStringMethod = (*env)->GetMethodID(env, editableClass, "toString", "()Ljava/lang/String;");
    jstring textContent = (jstring)(*env)->CallObjectMethod(env, editableObject, toStringMethod);

    const char *textCStr = (*env)->GetStringUTFChars(env, textContent, NULL);

    unsigned char *xorKeyBytes = NULL;
    int length = 0;

    bigint_to_bytes(textCStr, &xorKeyBytes, &length);

    char result[1024];
    for (size_t i = 0; i NewStringUTF(env, sanitizeString(result));
  }

  return (jstring)(*env)->CallObjectMethod(env, thiz, methodId, input, pos);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Ramadhan-2025`
- Path: `Reverse/ffiishy/src/fishy/app/src/main/cpp/native-lib.c`
- Commit: `3f9c899e896c517ff981599e894aee0ce3a11d75`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Reverse/ffiishy/src/fishy/app/src/main/cpp/native-lib.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
