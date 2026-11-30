# Profit Hub Tax & Accounting website

The new profithubfargo.com, rebuilt from the old SitePad/WordPress site on BigScoots for hosting on Vercel.

- `site/` is the finished website. This folder is what Vercel serves.
- `build.py` makes the pages. To change text, team bios or testimonials, edit the CONTENT section at the top and run `python3 build.py`.
- `raw/` holds the blog text copied from the old site. `build.py` needs it.

## Waiting on Tracey (the site works without these)

1. **Team bios:** add them to `TEAM` in `build.py`. They appear under each photo automatically.
2. **Testimonials:** add them to `TESTIMONIALS`. The "What Clients Say" section appears on Home and About once there is at least one. Use real quotes only.
3. **Review the new wording:** the Services page bullet lists, the three Goals blurbs without text on the old site, and the stats strip (30+ years · 3 core services · Local).
4. **Confirm the gallery captions** and that the second team photo is Joyelle.

---

## Go-live checklist

### Her current setup (checked November 30, 2026)

| Item | Where it is |
|---|---|
| Domain registration | **Name.com** (renews **Feb 3, 2027**) |
| DNS (nameservers) | **BigScoots**: ns1/ns2.bigscoots.com |
| Website | BigScoots server 38.65.226.4 |
| Email | Microsoft 365 (tenant Profithub360.onmicrosoft.com) |

Her **email records currently live at BigScoots** because BigScoots runs her DNS. If BigScoots is canceled before those records are moved, **her email stops working.**

Records that must be kept exactly as they are:

| Type | Name | Value |
|---|---|---|
| MX | @ | `0 profithubfargo-com.mail.protection.outlook.com` |
| TXT | @ | `v=spf1 include:spf.protection.outlook.com -all` |
| CNAME | autodiscover | `autodiscover.outlook.com` |
| CNAME | selector1._domainkey | `selector1-profithubfargo-com._domainkey.Profithub360.onmicrosoft.com` |
| CNAME | selector2._domainkey | `selector2-profithubfargo-com._domainkey.Profithub360.onmicrosoft.com` |
| TXT | _dmarc | `v=DMARC1; p=none;` |

There may be other records too, such as a Microsoft "MS=" verification TXT. **Screenshot the full DNS zone in BigScoots before changing anything.**

### Step 1: Put the site on Vercel (her live site isn't affected yet)

1. Create Tracey's free Vercel account (Hobby plan), ideally with an email she controls.
2. Put this folder in a GitHub repository, then in Vercel choose **Add New → Project → Import** that repo.
   - Framework preset: **Other**
   - Root Directory: **`site`**
   - Build command: leave empty. Output directory: leave empty.
3. Deploy. You'll get a `something.vercel.app` link to show Tracey before anything changes.

### Step 2: Turn on the contact form

1. Create a free form at formspree.io that sends to **joyelle@profithubfargo.com**, and confirm the email Formspree sends her.
2. Copy the form ID (the part after `/f/`) into `FORM_ACTION` in `build.py`. Run `python3 build.py` and push.
   Until then, the form opens the visitor's email app with the message filled in, so no inquiry is lost.

### Step 3: Move DNS off BigScoots (do this before canceling BigScoots)

The simplest route is to let **Name.com** handle DNS, since the domain is already registered there:

1. In Name.com, open the domain's **DNS Records** and add **every** record from the BigScoots screenshot, including all the email records above. For the website, use only these two:
   - `A` · `@` · the IP address Vercel shows (currently `76.76.21.21`)
   - `CNAME` · `www` · the value Vercel shows (currently `cname.vercel-dns.com`)
2. In Vercel, go to **Project → Settings → Domains** and add `profithubfargo.com` and `www.profithubfargo.com`. Use the exact values Vercel lists in step 1.
3. In Name.com, change **Nameservers** from ns1/ns2.bigscoots.com to Name.com's default nameservers.
4. Wait a few hours (it can take up to 48), then check:
   - Send an email to and from joyelle@ and Tracey's address. Both directions should work.
   - The site loads at both profithubfargo.com and www, with the padlock showing.
5. **Only after both work**, cancel BigScoots. Download a final backup from BigScoots first, just in case.

### Old web addresses

`vercel.json` sends the old blog post links, category pages and `/feed` to the new pages. Links already shared on Facebook or Google keep working.
