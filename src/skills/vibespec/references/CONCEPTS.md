# VibeSpec concepts

A specification records what a user expects and how a project makes that expectation testable. Consider an editor that saves drafts.

| Layer | Question | Example |
|---|---|---|
| L0 vision | What does the user need? | Reopen a saved draft without losing its text. |
| L1 contract | What observable promise can we check? | After a successful save, reopening the draft returns the saved text. |
| L2 architecture | Who owns the responsibility? | The draft store owns persistence and retrieval. |
| L3 runtime | How does the implementation satisfy it? | Write a new revision, publish it only after a successful write, then read the published revision. |

An invariant is a condition that must hold across operations. A failed save might be required to leave the last saved draft accessible. Record that requirement explicitly if the project needs it.

A trace link ties an implementation decision or test to the requirement it supports. The validator checks IDs, structural relationships and test annotations. A contract test exercises the public behavior. A state-machine test can also exercise sequences such as save, failed update and reopen when the project provides that test. Generated skeletons still need assertions.
