# Publish your page for free

Three ways. All free for a page like yours and all with a padlock (https). Checked on 30/11/2026; if a button changed its name, look for the closest one.

## Option 1 · Netlify Drop (the easiest, 1 minute)

1. On your computer, put your page in a folder by itself, with the file named **`index.html`** (that's how your assistant leaves it in `trabajos/landing/`).
2. Go to **app.netlify.com/drop**.
3. **Drag the whole folder** onto the dotted area. Done: it gives you an address like `odd-name-123.netlify.app`. Test it on your phone.
4. So it doesn't get deleted and you can rename it: **create an account** (with your email or Google) when it offers. In **Site configuration > Change site name** give it a name of your own: `yourbusiness.netlify.app`.
5. **Update the page:** in the site's dashboard, **Deploys** tab, drag the folder again.

If you don't touch the site for a long time, Netlify may pause it: you go to the dashboard and turn it back on. It doesn't happen with an active business.

## Option 2 · GitHub Pages (if you already use GitHub for your brain)

Advantage: your assistant can update it by itself, with a commit.

1. On GitHub, create a new **public** repository called `mi-pagina` (the page is public anyway; your brain stays private in another repository).
2. Upload `index.html` (button **Add file > Upload files**) or ask your assistant to do it from the `trabajos/landing/` folder.
3. In the repository: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. In one or two minutes the page is at `https://your-username.github.io/mi-pagina/`.

Every change to `index.html` is published by itself.

## Option 3 · Vercel or Cloudflare Pages (if someone technical helps you)

They work by connecting the GitHub repository from option 2. They are excellent, but they need a couple more steps, and Vercel treats any business page as «commercial use» (it may ask for a paid plan). To start, options 1 or 2 are enough.

## Your own domain (yourbusiness.com)

1. Buy the domain wherever you like (in your country there are often cheaper local registrars for country domains like `.in`, `.co.uk`, `.com.au`…). It costs little per year.
2. In Netlify: **Domain management > Add a domain**. It shows you which two DNS records to add where you bought the domain (almost always an `A` record and a `CNAME` for `www`). In GitHub Pages: **Settings > Pages > Custom domain**, and the records it shows.
3. Paste those records in the domain's dashboard (look for «DNS» or «DNS zone»). It takes from a few minutes to a day to start working.
4. Turn on the padlock (**HTTPS**): in Netlify it is automatic; in GitHub Pages, check **Enforce HTTPS** when it appears.

Ask your assistant «guide me to connect my domain in [Netlify / GitHub Pages]»: it tells you which record goes in each field, reading your dashboard from the screen you describe to it. Never give it the password of your domain registrar.

## Before publishing, always

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(On Mac, `python3`.) It must say **PASS**. If it says FAIL, the list tells you what to fix (an unfilled field, a button with no destination, a WhatsApp link written wrong). And the `revisor-de-landing` looks at it with human eyes before you send it to anyone for the first time.

## Measuring (optional, free)

- **Clicks to WhatsApp:** the button already carries a pre-filled text («Hi, I saw your page…»): every message that starts like that came from there.
- **Visits:** Netlify shows a basic count in the dashboard. If you want more (where they come from, what they look at), ask your assistant «add Google Analytics or Clarity to the landing»: it guides you to create the account and pastes the snippet. Mention on the page that you use cookies if your country requires it.
