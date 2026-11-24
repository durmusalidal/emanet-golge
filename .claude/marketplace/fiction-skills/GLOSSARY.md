# Fiction skills

A suite of interviewing skills for developing fiction. They share one story folder, one vocabulary, and one citation format so each skill can pick up another's output.

## Story project

**Story folder**:
The single folder that holds every planning file for one story. Every skill in the suite reads from and writes to it by fixed file names.
_Avoid_: project, workspace

**Story Contract**:
The confirmed agreement on a story's genre, tone, themes, central question, speculative rules, hard no's, and structure. Later suggestions are checked against it.
_Avoid_: story bible, style guide, overview

**Inventory**:
The list of idea clusters found in the user's notes and source documents, which the user marks keep, cut, or merge at the start of each organize session.
_Avoid_: digest, summary, triage list

**Sources**:
The user's original documents a story folder was built from, listed by path or link and never copied.

**Notes**:
Raw, unsorted story material the user drops into the story folder's `notes/` inbox, such as phone jots, transcripts, or pasted chats. Unlike Sources, notes live inside the folder.
_Avoid_: inbox items, scratch, drafts

**Structure**:
The backbone the user picks for the outline, such as emergent causal chains, three-act, Kishōtenketsu, or none. No structure is assumed until the user picks one.
_Avoid_: template, beat sheet

**Outline**:
The story's structure as a chain of units, each with an external event, an internal change, and a thematic beat. Lives in the story folder.
_Avoid_: plot, plan

**Unit**:
One step of the outline at the depth the user chose: a scene for a short story, a chapter for a novel, a book-level arc for a series. Each has a slug that scene files are named by.
_Avoid_: beat, section

**Loose thread**:
A plot idea from the notes, such as an event or a turn, that has a place in the outline but no unit yet. Waits at the bottom of the outline until the user places it.
_Avoid_: orphan, plot point, idea

**Draft**:
The user's written prose for one or more units. It lives wherever the user writes, never inside the story folder.
_Avoid_: manuscript, chapter text, pages

**Divergence**:
One place where a draft departs from its unit's external event, internal change, or thematic beat, or from the causal link into the next unit. Not a mistake: the user decides whether the draft or the outline wins.
_Avoid_: drift, deviation, error

## References

**Touchstone**:
A specific lesson the user took from a specific work, marked to emulate, avoid, or treat as mixed.
_Avoid_: reference, comp, influence

**Takeaway**:
One touchstone as recorded in a work file: a titled section with a stance, tags, a location in the work, and the user's own note.
_Avoid_: entry, note

**Catalog**:
The user's personal collection of work files holding their takeaways, plus the controlled vocabulary for tagging them. Lives outside the suite, at a configured path.
_Avoid_: library, database

**Reference Sheet**:
A document matching catalog takeaways to 2–4 specific planning needs for one story moment. Saved in the story folder.
_Avoid_: refs doc, mood board

**Reference Profile**:
A quick sketch of a whole work's themes, tropes, structure, and register, built from general knowledge rather than the catalog. Always labeled unvetted.
_Avoid_: vibe profile, comp

**Unvetted**:
Describes anything drawn from the model's general knowledge rather than the user's catalog or notes.

## Provenance

**Provenance tag**:
The label on any element a suite skill writes, showing where it came from: `[notes]` from the user's notes, `[implied]` a logical implication of them, `[new]` a suggestion the user hasn't accepted yet. Accepted items drop the tag and belong to the user.
_Avoid_: `[adopted]`, source tag

## Hosts

**Host**:
The application a skill runs inside, which decides how the skill reaches files and what it can reach at all. So far: Claude Code and the Writer desktop app. No skill names its host or behaves differently in one (ADR-0002).
_Avoid_: platform, client, runtime

**Alias**:
The short name a skill declares in its frontmatter alongside its real one, so `fiction-conflict` also answers to `conflict` in a host that supports it. Declared by the skill, never by the host.
_Avoid_: shortcut, nickname, short name

## Skill kinds

**Planning skill**:
A skill that builds the story by adding to the story folder, such as `fiction-outline` or `fiction-character`.
_Avoid_: generative skill, builder

**Diagnostic skill**:
A skill that tests what's already in the story folder or a draft and reports where it's weak, such as `fiction-gaps` or `fiction-scene`.
_Avoid_: review skill, checker

## Configuration

**Suite config**:
The one file, outside any story folder, holding settings every skill in the suite reads, such as the catalog path.
_Avoid_: settings, preferences
