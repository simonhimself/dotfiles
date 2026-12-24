## Workflow and Safety

- Ask before deleting any files or directories
- Don't modify .env files without explicit permission
- Create a new git branch before starting any feature work
- Write a brief summary of changes before committing
- Write clear comments to preserve intent for future agent sessions
- Use semantic commit messages in the format: type(scope): description
- Verify changes work before reporting a task as done

## Google Workspace (gog)

These rules override the installed gog skills, which favor broad access.

- When re-authorizing gog, keep the account's existing services exactly; never use `--services all-user` or add services without asking me
- Never complete Google sign-in or consent on my behalf; give me the command to run myself
- Gmail sending is blocked on purpose (`gog config no-send`); don't remove the guard or bypass it without asking me
