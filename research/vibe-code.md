Several folks reached out to me with questions about how I built ChapterPal without writing a single line of code. To avoid answering everyone separately, here's my work routine. I hope you find it helpful.

First of all, why no coding at all? My project's tech stack is Supabase/Postgres/TypeScript for the backend and React/TypeScript/Cloudflare for the frontend.

I'm good with Python and MySQL, so I have zero knowledge of my tech stack. Learning the entire stack to then be able to code/debug something by hand would take too much time. And honestly, I'm too old to be excited about learning React/TypeScript. Especially React.

Now my routine is as follows.

My first choice of model is always Gemini. It used to be 2.5 Pro, now it's 3 Pro.

I have a script that I run to compile all code and SQL files into one flat text file, where each file is separated from others with its path.

When I have a bug or a feature request, I run this script, get the full codebase as one text file, and paste it into Gemini in the AI Studio (free to use and limitless). I ask Gemini to look at the code and provide a fix/solution/feature.

Then I test it, and if it works as expected and I don't see any weird code changes (like it removed/rewritten some code without a clear purpose), I integrate the code and move on.

If it doesn't work, I don't torture Gemini. It's pointless and a waste of time to try to reason with it. I tell it that the fix didn't work, call it "clueless" (so that it starts doubting its "analysis") and then I ask it to print the paths to all code/SQL files that might be relevant to the issue. I also ask it to print all paths that depend on those paths.

Then I run the script that only takes the content of these paths, concatenates them into one flat text file, and I send this file to Claude. I tell Claude that it's not the entire codebase and that if, to be sure what the issue is, it needs to see more files, it must print the name(s) of the code file(s) it needs to see.

I don't print anything by hand, except when I give input-current_output-expected_output examples. I have shortcuts for all kinds of prompts.

In the (very!) rare situations where Claude cannot solve the issue, I ask Gemini to fully remove the buggy feature. In a new session, I ask Gemini to produce this feature from scratch. Gemini is very good for getting new features and poor for debugging.

That's it.

https://www.linkedin.com/posts/andriyburkov_several-folks-reached-out-to-me-with-questions-activity-7397295161673773056-f8Go?utm_source=share&utm_medium=member_desktop&rcm=ACoAABk-z-YBODc7jBOhv67jVZ-xfOHad47eEj4

---

I understand why wouldn't you use something like Claude Code, Gemini CLI or Cursor, because I too do not. But listing down the entire codebase in large codebase causes context rotting. Surely Gemini has 1 million context window, but you have to consider the attention budget. The more tokens you consume, lesser the efficiency of the Gemini's output.

I would suggest few changes to the process. 

Maintain three files:
(1) CONTEXT.md:  List Ultimate Goal, Current Focus, and To-Do List.
(2) INDEX.md: List File Paths + 1-line description of what each file does.
(3) vibe.sh: Create the script with two modes: (a) init - prints context + index (b) read <files>: Prints context + content of the specific files

Steps:
(1) Run ./vibe.sh init. Copy output to LLM.
(2) LLM reads the Map and tells you which files it needs (e.g., "Run ./vibe.sh read main.go").
(3) Run the command the LLM gave you. Copy output to LLM.
(4) LLM generates code AND updated text for CONTEXT.md (progress) or INDEX.md (new files).
(5) You paste the code into files and update your markdown notes.
