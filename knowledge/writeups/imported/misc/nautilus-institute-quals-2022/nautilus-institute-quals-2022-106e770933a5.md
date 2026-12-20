# Remote Flutter Widgets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6541A66017D0304`
> Repository: Nautilus-Institute/quals-2022
> Original path: discoteq/discoteq/rfw-1.0.2-web-patch/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/discoteq/discoteq/rfw-1.0.2-web-patch/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2022
**Difficulty:** 

## Description

A Flutter application can render remote widgets using the RemoteWidget widget, as in the following snippet: In this example, the "remote" widgets are hard-coded into the application.

## Concept

A Flutter application can render remote widgets using the RemoteWidget widget, as in the following snippet: In this example, the "remote" widgets are hard-coded into the application.

## Objective

Reproduce the documented solution for Remote Flutter Widgets and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting started
- Developing new local widget libraries

## Phases

### analysis: Getting started

A Flutter application can render remote widgets using the RemoteWidget widget, as in the following snippet: In this example, the "remote" widgets are hard-coded into the application.

```dart
// see example/hello

class Example extends StatefulWidget {
  const Example({Key? key}) : super(key: key);

  @override
  State createState() => _ExampleState();
}

class _ExampleState extends State {
  final Runtime _runtime = Runtime();
  final DynamicContent _data = DynamicContent();

  // Normally this would be obtained dynamically, but for this example
  // we hard-code the "remote" widgets into the app.
  //
  // Also, normally we would decode this with [decodeLibraryBlob] rather than
  // parsing the text version using [parseLibraryFile]. However, to make it
  // easier to demo, this uses the slower text format.
  static final RemoteWidgetLibrary _remoteWidgets = parseLibraryFile('''
    // The "import" keyword is used to specify dependencies, in this case,
    // the built-in widgets that are added by initState below.
    import core.widgets;
    // The "widget" keyword is used to define a new widget constructor.
    // The "root" widget is specified as the one to render in the build
    // method below.
    widget root = Container(
      color: 0xFF002211,
      child: Center(
        child: Text(text: ["Hello, ", data.greet.name, "!"], textDirection: "ltr"),
      ),
    );
  ''');
  
  @override
  void initState() {
    super.initState();
    _runtime.update(const LibraryName(['core', 'widgets']), createCoreWidgets());
    _runtime.update(const LibraryName(['main']), _remoteWidgets);
    _data.update('greet', { 'name': 'World' });
  }
  
  @override
  Widget build(BuildContext context) {
    return RemoteWidget(
      runtime: _runtime,
      data: _data,
      widget: const FullyQualifiedWidgetName(LibraryName(['main']), 'root'),
      onEvent: (String name, DynamicMap arguments) {
        // The example above does not have any way to trigger events, but if it
        // did, they would result in this callback being invoked.
        debugPrint('user triggered event "$name" with data: $arguments');
      },
    );
  }
}
```

### analysis: Developing new local widget libraries

A "local" widget library is one that describes the built-in widgets that your "remote" widgets are built out of. The RFW package comes with some preprepared libraries, available through [createCoreWidgets] and [createMaterialWidgets]. You can also create your own. When developing new local widget libraries, it is convenient to hook into the reassemble method to update the local widgets. That way, changes can be seen in real time when hot reloading.

```dart
// see example/local

class Example extends StatefulWidget {
  const Example({Key? key}) : super(key: key);

  @override
  State createState() => _ExampleState();
}

class _ExampleState extends State {
  final Runtime _runtime = Runtime();
  final DynamicContent _data = DynamicContent();
  
  @override
  void initState() {
    super.initState();
    _update();
  }

  @override
  void reassemble() {
    super.reassemble();
    _update();
  }

  static WidgetLibrary _createLocalWidgets() => LocalWidgetLibrary({
    'GreenBox': (BuildContext context, DataSource source) {
      return Container(color: const Color(0xFF002211), child: source.child(['child']));
    },
    'Hello': (BuildContext context, DataSource source) {
      return Center(child: Text('Hello, ${source.v(["name"])}!', textDirection: TextDirection.ltr));
    },
  });

  void _update() {
    _runtime.update(const LibraryName(['local']), _createLocalWidgets());
    _runtime.update(const LibraryName(['remote']), parseLibraryFile('''
      import local;
      widget root = GreenBox(
        child: Hello(name: "World"),
      );
    '''));
  }

  @override
  Widget build(BuildContext context) {
    return RemoteWidget(
      runtime: _runtime,
      data: _data,
      widget: const FullyQualifiedWidgetName(LibraryName(['remote']), 'root'),
      onEvent: (String name, DynamicMap arguments) {
        debugPrint('user triggered event "$name" with data: $arguments');
      },
    );
  }
}
```

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `discoteq/discoteq/rfw-1.0.2-web-patch/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/discoteq/discoteq/rfw-1.0.2-web-patch/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
