# QA Code Review Skill Post

I built a QA Code Review Skill that brings story context, engineering standards, and code changes into one review workflow.

The skill connects directly with JIRA through MCP, reads the relevant story details, and uses that context while reviewing the diff against the target branch. Instead of checking code in isolation, it evaluates the change against:

- Acceptance criteria and story requirements from JIRA
- Reference coding standard guidelines
- Internal business validation rules
- Project framework conventions
- Existing structure and implementation patterns
- The actual code diff from the target branch

The goal is to make code reviews more consistent, contextual, and useful for QA and engineering teams.

Traditional review often misses important business context because the reviewer has to manually jump between JIRA, internal docs, project guidelines, and the pull request. This skill pulls those signals together and helps identify issues such as:

- Missing or incomplete acceptance criteria coverage
- Business rule gaps
- Framework or architecture inconsistencies
- Validation edge cases
- Code quality issues
- Test coverage concerns
- Regression risks introduced by the diff

This is especially useful when reviewing changes across complex enterprise projects where the correct behavior is not always obvious from the code alone.

By combining JIRA story details, coding standards, business rules, framework knowledge, and branch diff analysis, the QA Code Review Skill helps reviewers focus less on collecting context and more on making high-quality review decisions.

For me, this is a practical step toward smarter QA automation: not replacing reviewers, but giving them better context at the exact moment they need it.

