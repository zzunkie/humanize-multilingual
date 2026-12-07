# Genre Guide: Product UI & Web Copy (`ui`)

Goal: Make the interface clear and immediate so the person knows what happened and what to click next.

## Keep the genre's purpose
- Keep buttons, navigation labels, and headlines short enough to fit existing layouts without wrapping or clipping.
- Keep helpful guidance in empty states and error messages, pointing straight to the next concrete action.

## What to cut or rewrite
1. **Literal English-to-target UI calques:** Replace stiff translations (Korean `존재하지 않습니다`, `발생하였습니다`, `시도해 주시기 바랍니다`, Japanese `あなたの`, PT-PT `utilizador`/`ficheiro`/`ecrã` in PT-BR, Spanish `APIs`/`URLs`) with native product phrasing.
2. **Over-polite bureaucracy:** Cut inflated honorifics and passive error prose ("An unexpected error has occurred while processing your request. Please kindly try again later.") in favor of direct recovery ("Couldn't save changes. Try again in a moment.").
3. **Cheerleader marketing inside functional UI:** Cut exclamation marks and empty praise in empty states or settings ("Start your supercharged workflow today!").
4. **Placeholder and link safety:** Keep every `{n}`, `%s`, and inline link token intact.

## Example
- **Before:** "No projects currently exist. Create a new project right now to kick off an efficient workflow!"
- **After:** "No projects yet. Open a folder to start your first task."
