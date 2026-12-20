# jstree

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1174E8D7745456AE`
> Repository: susers/Writeups
> Original path: AWD/RedHat-2018/web2/statics/admin/global/plugins/jstree/README.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/jstree/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Download or checkout the latest copy and include the scripts and styles in your web page. Then create an instance (in this case using the inline HTML). Listen for changes on the tree using events: And interact with the tree: For a complete list of configuration options, events and available functions refer to the [documentation][docs] and [demos][demo]. [docs]: http://jstree.com/docs [demo]: http://jstree.com/demo

## Concept

Download or checkout the latest copy and include the scripts and styles in your web page. Then create an instance (in this case using the inline HTML). Listen for changes on the tree using events: And interact with the tree: For a complete list of configuration options, events and available functions refer to the [documentation][docs] and [demos][demo]. [docs]: http://jstree.com/docs [demo]: http://jstree.com/demo

## Objective

Reproduce the documented solution for jstree and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting Started
- Getting Started (command 2)
- Getting Started (command 3)

## Phases

### analysis: Getting Started

Download or checkout the latest copy and include the scripts and styles in your web page. Then create an instance (in this case using the inline HTML). Listen for changes on the tree using events: And interact with the tree: For a complete list of configuration options, events and available functions refer to the [documentation][docs] and [demos][demo]. [docs]: http://jstree.com/docs [demo]: http://jstree.com/demo

Documented artifact:

$(function() {
  $('#container').jstree(/* optional config object here */);
});

  
    Root node
      
        Child node

### analysis: Getting Started (command 2)

Download or checkout the latest copy and include the scripts and styles in your web page. Then create an instance (in this case using the inline HTML). Listen for changes on the tree using events: And interact with the tree: For a complete list of configuration options, events and available functions refer to the [documentation][docs] and [demos][demo]. [docs]: http://jstree.com/docs [demo]: http://jstree.com/demo

Documented artifact:

$(function () {
  $('#container').on('changed.jstree', function (e, data) {
    console.log(data.selected);
  });
});

### analysis: Getting Started (command 3)

Download or checkout the latest copy and include the scripts and styles in your web page. Then create an instance (in this case using the inline HTML). Listen for changes on the tree using events: And interact with the tree: For a complete list of configuration options, events and available functions refer to the [documentation][docs] and [demos][demo]. [docs]: http://jstree.com/docs [demo]: http://jstree.com/demo

Documented artifact:

$(function () {
	$('#container').jstree(true).select_node('child_node');
});

## Source

- Repository: `susers/Writeups`
- Path: `AWD/RedHat-2018/web2/statics/admin/global/plugins/jstree/README.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/jstree/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
