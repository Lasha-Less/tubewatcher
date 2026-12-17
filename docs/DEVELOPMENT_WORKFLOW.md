# TubeWatcher Development Workflow

Use the Solo Agile Cycle to deliver TubeWatcher in small slices. Give each slice one outcome we can verify. Scale the design and review to the size of the change.

## Solo Agile Cycle

- **IDE  Idea and Backlog.** Choose a slice and write down the outcome it should deliver.

- **DES  Design.** Agree on just enough design to start and define the acceptance criteria.

- **IMP  Implementation.** Build the small increment and run relevant checks as work progresses.

- **TES  Testing and Verification.** Check the acceptance criteria and relevant failure cases.

- **INT  Integration and Demo.** Integrate the slice, run it in the wider workflow, and demonstrate the result.

- **REV  Review and Adjust.** Decide whether to accept the slice or make changes. Record follow-up work in the backlog, then return to IDE.

## Conversation Names and Handoffs

Use Project Framework for project-wide documents. Name a slice conversation C&lt;cycle&gt;.SL&lt;slice&gt;.&lt;stage&gt;: &lt;short title&gt;, for example C1.SL1.DES: Set up the repository. For cycle-wide work, omit the slice, as in C1.IDE: Choose the first slices.

Open a conversation for a new slice or when a stage needs a focused discussion, its own deliverable, or a clean handoff. Keep brief follow-ups in the current conversation and label the stage in the message. If you open a separate stage conversation, keep the same cycle number, slice number, and short title.

When a new conversation is useful, the assistant flags it, provides the exact title, and summarizes the decisions, current state, and next task. When work goes to Codex, include the acceptance criteria and a short plain-English summary. Review the changes, checks, and any open issues when Codex reports back.
