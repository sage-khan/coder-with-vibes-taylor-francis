# Tutorial: Build an AI Coding Copilot (a Real VS Code Extension)

This one's a different animal from the AI Code Reviewer tutorial elsewhere in this directory, and it's worth being precise about the difference before you start, because the two get confused constantly. The reviewer is a CLI tool you run against a diff after the fact, from outside the editor entirely. A copilot lives inside VS Code itself, as an actual extension, and its whole value is proximity: it sees the file you have open, the text you've selected, and it can act on that selection directly, explain it, refactor it, generate a test for it, without you ever leaving the editor to paste code into a chat window. If you've ever wondered what's actually happening inside the tools this book keeps referencing, this is the project that shows you, because you're building a small, real version of exactly that category of tool.

**Definition of done:** a VS Code extension you can install locally (via `F5` debug launch, no marketplace publishing required) that adds three commands, explain selection, refactor selection, generate tests for selection, each one reachable from the right-click context menu, and each one actually calling a real LLM API and inserting or displaying its response inside the editor rather than just logging to a console.

## Requirements

The realistic client here is a small dev team that wants a lightweight, private alternative to a commercial AI extension, one that uses their own API key and their own choice of model rather than a vendor's, and that does exactly three things well instead of twenty things poorly. Concretely:

- Right-clicking selected code in the editor shows three new commands: Explain Selection, Refactor Selection, Generate Tests for Selection.
- Explain Selection opens a side panel showing a plain-language explanation of what the selected code does.
- Refactor Selection sends the selection to the model with a refactoring prompt and shows the proposed replacement in a diff view before applying anything, never a silent overwrite.
- Generate Tests for Selection produces a real test file (matching the project's existing test framework where one is detectable) and offers to save it.
- The extension reads the API key from VS Code's own secret storage, never from a plaintext settings file, matching the secrets discipline Appendix B's checklist already holds the rest of this book to.

## Stack

VS Code extensions are written in TypeScript against the actual VS Code Extension API, `vscode.commands.registerCommand`, `vscode.window.activeTextEditor`, `vscode.window.createWebviewPanel` for the side panel, this is the real, documented, stable API every commercial VS Code AI extension is built on, not a simplified wrapper. Use `vscode.SecretStorage` (`context.secrets`) for the API key specifically, it's the extension API's own built-in encrypted store, and it's a meaningfully better default than asking a user to paste a key into `settings.json`, which is what a lot of hobby extensions do and shouldn't. For the diff view on Refactor Selection, use `vscode.diff`, the same built-in command VS Code's own source-control diff view runs on, rather than building a custom webview diff renderer from scratch; you get syntax highlighting and VS Code's native diff UI for free.

The one real decision: do you call the model directly from the extension's own process, or run a small local proxy server between the extension and the API? Call it directly for this build. A proxy adds real value once you're distributing an extension to a team and want centralized rate-limiting or cost tracking, the same "not yet" judgment Chapter 20's Build Order asks you to make deliberately, but for a single-developer or small-team tool it's unnecessary infrastructure standing between you and the thing actually working.

## Architecture

`extension.ts` is the entry point; it registers the three commands and reads the stored API key on activation. Each command handler grabs the current selection via `vscode.window.activeTextEditor.selection`, builds a prompt specific to that command (explain, refactor, or generate-tests), calls the model, and routes the result to the right UI surface: a webview panel for explanations, `vscode.diff` for refactors, a save-file prompt for generated tests. A small `promptTemplates.ts` file holds the three CIPFE-shaped prompts as plain template strings, kept separate from the API-calling code so you can tune wording without touching the extension logic.

## Stage 1: scaffold the extension and get one command working

```
Persona: You are a TypeScript developer building a VS Code extension
using the official Extension API and Yeoman's generator-code
scaffold.

Context: I'm building a minimal AI coding copilot extension with three
planned commands, but I want to start with just one working end to
end: a command that takes the current editor selection and logs it to
the VS Code output channel, to confirm the extension activation and
command registration actually work before any API calls exist.

Instruction: Scaffold a new TypeScript VS Code extension (via `yo code`) named
ai-copilot, and implement one command, aiCopilot.explainSelection,
registered in package.json's contributes.commands and bound in
extension.ts, that reads the active editor's current selection and
writes it to a new output channel named "AI Copilot".

Format: Standard generator-code project structure, plus the modified
extension.ts and package.json.
```

Press `F5` in VS Code to launch the Extension Development Host, select some code in a test file, run the command from the command palette, and confirm the selected text actually appears in the AI Copilot output channel. Nothing else in this tutorial matters if this basic loop doesn't work first.

## Stage 2: real API key storage and the explain command, for real

```
Persona: You are the same developer, now wiring in the actual model
call and secret storage.

Context: The scaffold from Stage 1 can already read the current
selection. I need to store an API key securely and use it for a real
call.

Instruction: Add a command, aiCopilot.setApiKey, that prompts the user via
vscode.window.showInputBox (password: true) and stores the result in
context.secrets using VS Code's SecretStorage API. Then implement the
real explainSelection command: read the key from secret storage, send
the selected code to [Claude/GPT-4] with a prompt asking for a plain-
language explanation aimed at a developer unfamiliar with this
specific file, and display the response in a new webview panel
titled "Explanation" rather than the output channel from Stage 1.

Format: Extend extension.ts and package.json's contributes.commands
with the new setApiKey command; add a small promptTemplates.ts holding
the explain prompt as a template string.
```

Run Set API Key first, paste a real key, then run Explain Selection against a real, slightly non-obvious function. Read the explanation critically: if it's generic ("this function does some processing"), the prompt in `promptTemplates.ts` needs more context about the surrounding file, not a bigger model.

## Stage 3: refactor with a real diff view, never a silent overwrite

```
Persona: You are the same developer, adding the second command.

Context: extension.ts already has a working explainSelection command
with secure key storage. I need refactorSelection to never silently
overwrite the user's code.

Instruction: Implement aiCopilot.refactorSelection: send the selection to the
model with a refactoring prompt (clean up without changing behavior,
per this book's SOLID/YAGNI discipline), then show the proposed
replacement using vscode.diff, comparing the original selection
against the proposed version in two virtual documents, rather than
applying any change directly. Only if the user then runs a separate
confirm command, aiCopilot.applyLastRefactor, does the actual file get
edited, via a WorkspaceEdit.

Format: Extend extension.ts, promptTemplates.ts, and
contributes.commands with both new commands.
```

## Stage 4: generate tests, and check the extension against a real file

```
Persona: You are the same developer, adding the third command.

Context: Explain and refactor both work. I need test generation to
detect the project's existing test framework rather than guessing.

Instruction: Implement aiCopilot.generateTests: check the open workspace for
a package.json (Jest/Vitest signal) or a pytest.ini/pyproject.toml
(pytest signal) to decide which framework's conventions to prompt for,
send the selection plus that framework context to the model, and offer
to save the result via vscode.window.showSaveDialog rather than
inserting it directly into the current file.

Format: Extend extension.ts, promptTemplates.ts, and
contributes.commands.
```

Test all three commands against a real, moderately complex function in an actual project you have open, not a toy three-line example. A copilot that only works on trivial code isn't proving anything.

## What verified actually looks like

With the Extension Development Host running against a real project: select a genuinely non-trivial function, run Explain Selection and confirm the explanation references something specific to that function rather than generic boilerplate; run Refactor Selection and confirm the diff view shows a real side-by-side comparison, and confirm nothing in your actual file changed until you explicitly ran Apply; run Generate Tests and confirm the output file matches the project's actual test framework and imports the right module. Then close and relaunch the Extension Development Host and confirm your API key is still there without re-entering it, secret storage that doesn't survive a restart isn't actually secret storage, it's a bug.
