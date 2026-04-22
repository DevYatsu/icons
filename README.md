# icons

A list of MIT licensed icons.

Need to add these:
- https://github.com/catppuccin/vscode-icons/tree/main/icons
- https://github.com/vscode-icons/vscode-icons/tree/master/icons
- https://github.com/material-extensions/vscode-material-icon-theme/tree/main/icons

## Purpose

Make it for an end user to download an icon pack for use locally, for instance in an offline application.

## How to use these icons ?

The simplest approach is to use `vscode-icons-js`, a package that returns the icon name for a given file extension, leaving us only with the task of rendering the icon file.

However, it seems there is no equivalent for catppuccin and material icons. I could write these packages myself but I don't want to lose to much mental power, so the solution i choose is to use some generative AI in order to rename icons in a unified way following the name spec of vscode-icons.

This way we could use `vscode-icons-js` but for any icon library !

