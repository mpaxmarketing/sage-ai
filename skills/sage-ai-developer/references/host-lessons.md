# Host Lessons

Read this file only when the Product Meta says the product runs on shared web hosting. These lessons came from a product built on a shared cPanel host. The Product Meta keeps the facts that belong to one product, such as the cron minute.

- The host's firewall, such as Mod_Security, judges the content of a form post. A post it refuses returns a bare Not Acceptable page, the request never reaches the code, and whatever was typed is lost. A form that posts markup or code is checked with a real post through the live site before anything is built on it.
- A host firewall can refuse any post that carries the token @import, whatever its size. A card or a stylesheet in a post loads fonts with a link tag and never with @import.
- A host or an application can send a Content-Security-Policy that blocks inline style attributes. A brief never offers an inline style as a fallback for a missing class. Check what the page's policy allows, and use an existing class or add one to the stylesheet.
- A new folder in the working copy is a new folder on the server. A deploy script that refuses to compare anything when a directory does not list needs the remote directory created by hand before the first deploy that carries it.
- A cron command takes its PHP binary from an existing working cron entry, never from an assumption. On a cPanel host the default path can run a different PHP than the site does.
- A change to a production .htaccess carries a pre-authorized rollback inside its live deploy instruction. A syntax error in that file returns a 500 on every page it governs, and where there is no staging the whole site shows it. The instruction checks the site after the deploy. On any 5xx it reverts that one file to its previous committed version and redeploys it at once, without waiting for a dry run. This is the one exception to the two instruction deploy, and it covers only the file the instruction changed.
- A host can hold more than one .htaccess file. A step that edits one names its folder by path.
- A deploy that changes a function's contract and its callers together runs outside the cron window. A restricted deploy that takes one pattern runs once per file, so the server holds a mix of old and new files between the first upload and the last. The Product Meta names the cron window.
