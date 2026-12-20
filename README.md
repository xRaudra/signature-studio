# Signature Studio

[Open Studio](https://xraudra.github.io/signature-studio/) · [Download the editor and launcher](https://github.com/xRaudra/signature-studio/archive/refs/heads/main.zip)

![Desktop layout](desktop.png)

![Dark, light and transparent mobile layouts](variants.png)

The default responsive layout uses a 418 px desktop card with a left icon rail and right portrait. Below 418 px of available space, supporting clients stack the portrait, details and horizontal icon tray. Mail apps can change styles, block images or ignore responsive sizing. Use the Desktop or Stacked overrides to lock a layout.

## Automatic uploads

The public editor never holds GitHub credentials. Automatic publishing is available in the optional local launcher.

1. Install [Python 3](https://www.python.org/downloads/) and [GitHub CLI](https://cli.github.com/). Run `gh auth login` with an account that can write to xRaudra/portfolio-website.
2. Extract the downloaded ZIP. In that folder, open a terminal and run `py auto_upload.py` on Windows or `python3 auto_upload.py` on macOS or Linux. Keep the terminal open.
3. In the browser tab it opens, restore your saved editable copy if desired. Expand **Automatic image uploads** and enable the checkbox before changing images.
4. After five seconds without changes, the launcher publishes newly generated GIFs, icons and badges to the public portfolio repository under media/signature-assets. The original filename is reused with a .gif or .png extension. Special characters are normalized and reserved names are prefixed with custom-. Matching files are replaced, which can change older signatures. Rename your source to keep a separate version. Each changed upload creates a Git commit and triggers the portfolio deployment. Uncheck to cancel pending changes. Already uploaded versions can remain in Git history.
5. Once Vercel serves the new files, copy the signature again and replace it in Gmail. Updated URLs include a content version to help refresh cached images. Stop the launcher with Ctrl+C.

The local launcher uses the installed GitHub CLI. Never paste access tokens into the studio or commit personalized editable copies, which contain your original photo and contact details.

## Manual publishing

1. Set your own details, portrait, badge and icon links. Sample entries are for preview. Choose a theme and save a private editable copy.
2. In Publish & copy, download changed assets. Upload only the exported images with unchanged names to the [portfolio folder](https://github.com/xRaudra/portfolio-website/upload/main/media/signature-assets).
3. Wait for Vercel, then choose Check hosted images and Copy for Gmail. Paste into Gmail Settings → General → Signature, select defaults and save.
