> **This is a copy of [dooit](https://github.com/dooit-org/dooit) by kraanzu.** Go there for updates, questions and issues.

![DOOIT](imgs/banner.png)

# Dooit ✔️
*A todo manager that you didn't ask for, but needed !*

[![Wiki](https://img.shields.io/badge/Wiki-Dooit-white?style=flat-square)](https://dooit-org.github.io/dooit/)
![PyPI Downloads](https://static.pepy.tech/badge/dooit)
[![GitHub issues](https://img.shields.io/github/issues/dooit-org/dooit?color=red&style=flat-square)](https://github.com/dooit-org/doit/issues)
[![GitHub stars](https://img.shields.io/github/stars/dooit-org/dooit?color=green&style=flat-square)](https://github.com/dooit-org/doit/stargazers)
[![Support Server](https://img.shields.io/discord/989186205025464390.svg?label=Discord&logo=Discord&colorB=7289da&style=flat-square)](https://discord.gg/WA2ER9MBWa)

-----------------------------

# Installation 📦

You need Python 3.9 or newer. This installs version 3.4.0 from this copy:

```bash
pip install git+https://github.com/peaceezen0519/dooit@v3.4.0
```

Or, with [uv](https://docs.astral.sh/uv/), as a separate tool:

```bash
uv tool install git+https://github.com/peaceezen0519/dooit@v3.4.0
```

`pip install dooit` installs the original project's version, without the changes made here.
The other ways to install it, and how to configure it, are in [the wiki](https://dooit-org.github.io/dooit/).

# Features 🌟

- An interactive & beautiful UI
- Fully customizable, you can configure your bar, your colors and how everything is displayed!
- Extensible, python config file allows you to do as much as you like!
- Vim like keybindings
- Topicwise separated Todo Lists (With branching)

**Note: See [CHANGELOG.md](CHANGELOG.md) to get more details on changes and feature additions!**

# Usage and configuration :gear:

```bash
dooit                      # open your todos
dooit --db work.db         # use another file for the todos
dooit --config my.py       # use another config file
dooit config-loc           # show where the config file belongs
```

After launching the app, You can press the `?` key to know the keybindings!

| Key | What it does |
| --- | --- |
| `a` / `A` | add an item next to / below the highlighted one |
| `i`, `d`, `r`, `e` | edit the description, due date, recurrence, effort |
| `c` | complete a todo, or open it again |
| `j` / `k`, `J` / `K` | go down / up, move the item down / up |
| `z` | show or hide the items below |
| `Y`, `p` / `P` | copy an item with everything below it, paste it below / above the highlighted one |
| `+` / `-` | change the urgency |
| `xx` | remove an item |
| `tab` | switch between workspaces and todos |
| `ctrl+q` | quit |

## Example

Start with an empty list (`dooit --db example.db`) and type:

| Type this | What happens |
| --- | --- |
| `a` `Home` `enter` | adds the workspace "Home" |
| `tab` | goes to its todos |
| `a` `Buy paint` `enter` | adds a todo |
| `d` `2027-01-05 18:00` `enter` | sets its due date |
| `a` `Paint the kitchen` `enter` | adds a second todo |
| `A` `Move the table` `enter` | adds a todo below it |
| `a` `Cover the floor` `enter` | adds another one next to that |
| `c` | completes it |

The list then looks like this:

```
┏━ Workspaces ━━━┓┏━ Todos ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                ┃┃                                                                      ┃
┃  Home          ┃┃  o Buy paint                                  2027-01-05 (18:00) !1  ┃
┃                ┃┃  o Paint the kitchen                                  -          !1  ┃
┃                ┃┃    o  Move the table                                  -          !1  ┃
┃                ┃┃    x  Cover the floor                                 -          !1  ┃
┃                ┃┃                                                                      ┃
```

# Screenshots 🖼️

> [!NOTE]
> The configurations below heavily use [Dooit Extras](https://github.com/dooit-org/dooit-extras)

Some screenshots of app with different customized configuration <3

<details>
  <summary>An icy configuration based on NordTheme ❄️ </summary>
  
![Preview 1](./imgs/config1.png)

</details>

<details>
  <summary>A colorful configuration based on Catpuccin 🐱 </summary>
  
![Preview 2](./imgs/config2.png)

</details>

<details>  
  <summary>A calm configuration based on Everforest 🌲 </summary>
  
![Preview 3](./imgs/config3.png)

</details>


# Contribution 🤝
- Want to contribute? Feel free to open a PR! 😸
- Got some ideas for improvements? I'm all ears! 👂
- If you have an idea that related to customizability, open an issue at [Dooit Extras](https://github.com/dooit-org/dooit-extras/issues/new) instead

----------------------------

#### Other TUI projects 🤓 :
If you liked dooit then you might wanna try out some of my other TUI projects as well
- [smassh](https://github.com/kraanzu/smassh) - A typing-test app for terminal
