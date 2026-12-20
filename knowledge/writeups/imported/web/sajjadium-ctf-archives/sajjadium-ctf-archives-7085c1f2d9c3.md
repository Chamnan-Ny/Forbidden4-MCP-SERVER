# What is Flight?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-380ACC90DCBBF6F5`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RCTF/2021/web/Easyphp/flight/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2021/web/Easyphp/flight/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

By default, route patterns are matched against all request methods. You can respond to specific methods by placing an identifier before the URL. You can also map multiple methods to a single callback by using a | delimiter:

## Concept

By default, route patterns are matched against all request methods. You can respond to specific methods by placing an identifier before the URL. You can also map multiple methods to a single callback by using a | delimiter:

## Objective

Reproduce the documented solution for What is Flight? and recover the flag.

## Prerequisites

- Flight requires PHP 5.3 or greater.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Method Routing
- Method Routing (command 2)
- Regular Expressions
- Named Parameters

## Tools

file, john

## Phases

### analysis: Method Routing

By default, route patterns are matched against all request methods. You can respond to specific methods by placing an identifier before the URL. You can also map multiple methods to a single callback by using a | delimiter:

```php
Flight::route('GET /', function(){
    echo 'I received a GET request.';
});

Flight::route('POST /', function(){
    echo 'I received a POST request.';
});
```

### analysis: Method Routing (command 2)

By default, route patterns are matched against all request methods. You can respond to specific methods by placing an identifier before the URL. You can also map multiple methods to a single callback by using a | delimiter:

```php
Flight::route('GET|POST /', function(){
    echo 'I received either a GET or a POST request.';
});
```

### analysis: Regular Expressions

You can use regular expressions in your routes:

```php
Flight::route('/user/[0-9]+', function(){
    // This will match /user/1234
});
```

### analysis: Named Parameters

You can specify named parameters in your routes which will be passed along to your callback function. You can also include regular expressions with your named parameters by using the : delimiter: Matching regex groups () with named parameters isn't supported.

```php
Flight::route('/@name/@id', function($name, $id){
    echo "hello, $name ($id)!";
});
```

### analysis: Named Parameters (command 2)

You can specify named parameters in your routes which will be passed along to your callback function. You can also include regular expressions with your named parameters by using the : delimiter: Matching regex groups () with named parameters isn't supported.

```php
Flight::route('/@name/@id:[0-9]{3}', function($name, $id){
    // This will match /bob/123
    // But will not match /bob/12345
});
```

### analysis: Optional Parameters

You can specify named parameters that are optional for matching by wrapping segments in parentheses. Any optional parameters that are not matched will be passed in as NULL.

```php
Flight::route('/blog(/@year(/@month(/@day)))', function($year, $month, $day){
    // This will match the following URLS:
    // /blog/2012/12/10
    // /blog/2012/12
    // /blog/2012
    // /blog
});
```

### analysis: Wildcards

Matching is only done on individual URL segments. If you want to match multiple segments you can use the * wildcard. To route all requests to a single callback, you can do:

```php
Flight::route('/blog/*', function(){
    // This will match /blog/2000/02/01
});
```

### analysis: Wildcards (command 2)

Matching is only done on individual URL segments. If you want to match multiple segments you can use the * wildcard. To route all requests to a single callback, you can do:

```php
Flight::route('*', function(){
    // Do something
});
```

### analysis: Passing

You can pass execution on to the next matching route by returning true from your callback function.

```php
Flight::route('/user/@name', function($name){
    // Check some condition
    if ($name != "Bob") {
        // Continue to next route
        return true;
    }
});

Flight::route('/user/*', function(){
    // This will get called
});
```

**Expected:** returning true from your callback function.

### analysis: Route Info

If you want to inspect the matching route information, you can request for the route object to be passed to your callback by passing in true as the third parameter in the route method. The route object will always be the last parameter passed to your callback function.

```php
Flight::route('/', function($route){
    // Array of HTTP methods matched against
    $route->methods;

    // Array of named parameters
    $route->params;

    // Matching regular expression
    $route->regex;

    // Contains the contents of any '*' used in the URL pattern
    $route->splat;
}, true);
```

### analysis: Mapping Methods

To map your own custom method, you use the map function:

```php
// Map your method
Flight::map('hello', function($name){
    echo "hello $name!";
});

// Call your custom method
Flight::hello('Bob');
```

### analysis: Registering Classes

To register your own class, you use the register function: The register method also allows you to pass along parameters to your class constructor. So when you load your custom class, it will come pre-initialized. You can define the constructor parameters by passing in an additional array. Here's an example of loading a database connection: If you pass in an additional callback parameter, it will be executed immediately after class construction. This allows you to perform any set up procedures fo

```php
// Register your class
Flight::register('user', 'User');

// Get an instance of your class
$user = Flight::user();
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RCTF/2021/web/Easyphp/flight/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2021/web/Easyphp/flight/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
