# Agents and Windows ... and Whales - Oh My!

(How to wrangle a multi-agent, multi-repo workspace while maintaining focus)

What I wanted was simple: For each [Task] from [Some Ticket System], I want a "window" that has a terminal , a browser with [Ticket] and PR, an Editor, and an Agent.   I want this all in "one view" so that it's easy to work between the agent, PR reviews, and viewing, and sometimes editing, code.  The [Task] and PR and other reference web pages are there for reference while reviewing and author-responding to PRs, and looking up stuff the agent references, or gets wrong.

The Browser needs to be fully functional though - password-keeper, full JavaScript, full cookies.

The Editor needs to be fully functional - IntelliSense, LSP linting, syntax highlighting, access to language docs.

The Agent window needs to be a proper harness.  No halfway features will do here either.

Then there's automation - When a [Task] is started - create a new "window", open an agent instance - prompted to solve the [Task], open the [Task] in Browser, open an Editor onto the default page of the app (README.md ?)  
When code is "ready", make it *easy* to review the diff, prepare the commit - with an agent-supplied git comment, push to the remote repo - GitHub, prepare the PR title and body, create the PR.  
After GitHub Copilot has "reviewed" the PR - more automation to produce the author-response updates to the code - with "human in the loop" - the IDE User controls what is fixed, responses to out-of-scope and wont-fix findings.     
Then make it *easy* to clean up after the [Task] is complete - tear it ALL down.

Let's briefly codify this list - the rest of this post will reference it :

1. One window holds the ticket, the worktree, the agent, and a browser.
2. A worktree is created from the ticket, with no script of mine.
3. A project spans several repos.
4. The tracker (Jira) is reachable by the agent through a supported interface.
5. The browser is embedded and driven from the same window.

## Enter the Whale - Orca

No, not The Whale (played by Brendan Fraser), nor "The Whale" Orca (played by ... Nepo and Yaka ?).  
This Orca is "... a desktop IDE for running multiple AI coding agents side by side."  
Centered on git-worktree, each worktree is provided with a full workspace - its own terminal, git UI client, agent instance.

By default, Orca has :

- One window holds the ticket, the worktree, the agent, and a browser.
- A worktree is created from the ticket, with no script of mine.
- A project spans several repos.
- The tracker (Jira) is reachable by the agent through a supported interface.
- The browser is embedded and driven from the same window.

Orca has a robust Plugin API, and one custom plugin fills in a couple of "gaps" from the above default functionalities :

- Kickoff (modded) - Open the browser and default editor page on "starting" a Task / Worktree

## Editor Basics - A "Basic" Editor is OK

Opening Orca for the first time is entering into a new realm of agentic-assisted programming.  You will very quickly find yourself immersed in the Architectural Engineer role, and no longer in the Software Engineer role, nor even the Software Coder role.

Agents have become **that good** in the past few months.   We very rarely have to actually write *code* anymore - we have to direct agents on what to do and how to "think" about the code and its design.

Given this entrance to the portal of an Architecturally Driven software creation environment, a *simple* editor that just does syntax-highlighting is OK.  That's all we need.

The Git Diff highlighting is intelligent and provides word-diff highlighting between similar lines - so it's *very* easy to read.

## What the Whale leaves behind

Besides a trail of broken fishing boats and harbour docks, it ...   Oh, wrong Orca.  
Some of the "left out" in the Orca ADE (Agentic Development Environment) is above: a simple, workable Editor.  
There is also no Debugger.  Some low-level software engineers will bristle HARD at this gap.

We don't do real "debugging" in the Agent world anymore.  We paste the "error", or describe why a given screenshot is "wrong", and the agent traces 10,000 lines of code, and works out the correct and accurate line to "fix", or CSS and HTML to edit for correction.   It does this even if the provided error for image explanation is actually not the **root cause** of the error - agents are fantastically good at finding the edge-case scenario resulting in the given error.  
Debuggers are nearly dead IMHO.

## How did I get here: Oh, what a Journey it Has Been  
Starting in VSCode - The Popular IDE

I started in VSCode.  Asked Claude to allow me to "see" agents on multiple tasks at once; keep the issue list in GitHub.  The result worked great.  The VSCode integrated browser displays issues with apparent ease; JavaScript and WebSocket appear to work - GitHub push updates on PR actions like Copilot work ok.  
Then my project began to span multiple repos.  Github Project collects issues from multiple repos.  It doesn't have an effective ordering.  More importantly, this project is a single project with multiple components - organizing the task list is not about coordinating work *between* repos; this work is about coordinating work *across* repos.  Another part of that organization is building the "dependency tree" of issues - tracking blocked-by/blocking, and ordering accordingly.  Milestones are also desired for this project - which Github Project does not have at all.

  Github Project is not up to the task And Github stops being able to easily manage the project.  GitHub Projects are not multi-repo.

After some agent research and discussion, I next tried Redmine.  A simple Issue tracker that's Free, satisfies my affinity for Ruby/Rails, is well known in the Ruby community, and has apparent "Git Integration".  Not GitHub integration, though.    Claude created a review-findings plugin to attempt to integrate Github PR's efficiently into the issues.  
After writing agent-authored architecture and design docs for the Redmine plugins, and ten or so tasks into the 50-task list of things to do -  the friction of creating my solution out of a partial starting point began to emerge.

Now about 5 weeks into the bike-shedding of "tool creation", I decided to "roll my own" Ticket Tracker.

## Skuld - Old Norse - "obligation"

In looking to name my newly bespoke ticket tracker, the agent came up with this nugget.  Sounds cool and topical, if you happen to know Old Norse.  I don't, though I am Norwegian, so this immediately appealed.  "Skuld" it is.  
After a few cycles iterating on this idea - and a few more weeks of time - I have a separate git-repo of "issues", constantly updated by some bash automation and integrated with GitHub and VSCode.

Now I've moved relevant issues off Redmine to start building out VSCode plugins and auotmation - an Extension left-panel to "view" the Skuld issues, buttons and scripts for the various required features of my ideal environment.

And now I'm pushing 200 tasks in the todo list.  And starting to question the wisdom of "roll your own" task manager, as well as my colloquial "Life Choices".

## Tmux, Ghostty, Herder, Jira

In that review of "Life Choices", and pushing agents to **"think harder"** - suggested solutions started to come up of how to get an integrated browser that *worked* in all ways.  There so many combinations of plugins, extensions, etc between all of these tools.  Wrapping a browser into the tool's "window" is a lot harder than it looks

