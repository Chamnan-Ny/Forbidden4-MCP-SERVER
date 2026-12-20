# Blogodogo 1/2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD01AF64BFB2A680`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Web/Blogodogo-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Web/Blogodogo-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

44 solves / 417 points Difficulty: Medium Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

44 solves / 417 points Difficulty: Medium Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for Blogodogo 1/2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

python, file, docker

## Phases

### enumeration: Enumeration

Home page: A typical blog page. In here, we can see the admin user: And he has a secret blog post! When we click one of those posts, we can report a post: In this challenge, we can download a file: POST route /post/report: This route will check the URL parameter is starts with http://localhost:5000/ via regular expression (regex). /app/bot/bot.js: If the regex pattern is matched, it'll let the bot login as admin, and go to the provided URL. Then, in GET route /post/: If the post is in draft, and

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Web/Blogodogo-1-2)-[2023.05.13|19:59:40(HKT)]
└> file blog.zip
blog.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Web/Blogodogo-1-2)-[2023.05.13|19:59:41(HKT)]
└> unzip blog.zip
Archive:  blog.zip
   creating: blogodogo/
  inflating: blogodogo/requirements.txt
  inflating: blogodogo/docker-compose.yml
  inflating: blogodogo/config.py
   creating: blogodogo/templates/
   creating: blogodogo/templates/pages/
  inflating: blogodogo/templates/pages/add_post.html
  inflating: blogodogo/templates/pages/register.html
  inflating: blogodogo/templates/pages/index.html
  inflating: blogodogo/templates/pages/404.html
  inflating: blogodogo/templates/pages/profile.html
  inflating: blogodogo/templates/pages/author.html
  inflating: blogodogo/templates/pages/about.html
  inflating: blogodogo/templates/pages/login.html
  inflating: blogodogo/templates/pages/post.html
   creating: blogodogo/templates/components/
  inflating: blogodogo/templates/components/flash.html
  inflating: blogodogo/templates/components/footer.html
  inflating: blogodogo/templates/components/base.html
  inflating: blogodogo/templates/components/header.html
  inflating: blogodogo/templates/components/navbar.html
   creating: blogodogo/static/
   creating: blogodogo/static/assets/
  inflating: blogodogo/static/assets/favicon.ico
   creating: blogodogo/static/assets/img/
  inflating: blogodogo/static/assets/img/about-bg.jpg
  inflating: blogodogo/static/assets/img/contact-bg.jpg
  inflating: blogodogo/static/assets/img/home-bg.jpg
  inflating: blogodogo/static/assets/img/post-bg.jpg
  inflating: blogodogo/static/assets/img/post-sample-image.jpg
   creating: blogodogo/static/css/
  inflating: blogodogo/static/css/styles.css
   creating: blogodogo/static/js/
  inflating: blogodogo/static/js/scripts.js
   creating: blogodogo/src/
  inflating: blogodogo/src/routes.py
  inflating: blogodogo/src/models.py
  inflating: blogodogo/src/utils.py
  inflating: blogodogo/src/__init__.py
  inflating: blogodogo/src/forms.py
   creating: blogodogo/bot/
  inflating: blogodogo/bot/bot.js
  inflating: blogodogo/bot/package.json
  inflating: blogodogo/Dockerfile
  inflating: blogodogo/app.py
```

### enumeration: Enumeration (command 2)

Home page: A typical blog page. In here, we can see the admin user: And he has a secret blog post! When we click one of those posts, we can report a post: In this challenge, we can download a file: POST route /post/report: This route will check the URL parameter is starts with http://localhost:5000/ via regular expression (regex). /app/bot/bot.js: If the regex pattern is matched, it'll let the bot login as admin, and go to the provided URL. Then, in GET route /post/: If the post is in draft, and

```python
@bp_routes.route("/post/report", methods=["POST"])
def report_post():
    url = request.form.get("url", "")

    if not re.match("^http://localhost:5000/.*", url):
        flash("URL not valid, please match: ^http://localhost:5000/.*", "warning")
        return redirect(url_for('bp_routes.index'))

    subprocess.run(["node", "/app/bot/bot.js", url])
    flash("Your request has been sent to an administrator!", "success")
    return redirect(url_for('bp_routes.index'))
```

### enumeration: Enumeration (command 3)

Home page: A typical blog page. In here, we can see the admin user: And he has a secret blog post! When we click one of those posts, we can report a post: In this challenge, we can download a file: POST route /post/report: This route will check the URL parameter is starts with http://localhost:5000/ via regular expression (regex). /app/bot/bot.js: If the regex pattern is matched, it'll let the bot login as admin, and go to the provided URL. Then, in GET route /post/: If the post is in draft, and

```js
// required packages
const puppeteer = require("puppeteer");

// variables
const host = process.env.HOST;
const adminUsername = process.env.ADMIN_USERNAME;
const adminPassword = process.env.ADMIN_PASSWORD;

// sleep
const delay = (time) => {
    return new Promise(resolve => setTimeout(resolve, time));
}

// navigate
async function goto(url) {
	const browser = await puppeteer.launch({
		headless: true,
		ignoreHTTPSErrors: true,
		args: [ "--no-sandbox", "--ignore-certificate-errors" ],
		executablePath: "/usr/bin/chromium-browser"
	});

	const page = await browser.newPage();
	await page.setDefaultNavigationTimeout(5000);

    // Setup bot context
    await page.goto(host + "/login");
	const username = await page.waitForSelector("#username");
	const password = <REDACTED_SECRET> page.waitForSelector("#password");
	await username.type(adminUsername);
	await password.type(adminPassword);
	await page.keyboard.press("Enter");
    await page.waitForNavigation();

    // Go to provided URL
	try {
	    await page.goto(url);
	} catch {}

    await delay(1000);

    browser.close();
	return;
}

if (process.argv.length === 2) {
    console.error("No URL provided!");
    process.exit(1);
}

goto(process.argv[2]);
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Web/Blogodogo-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Web/Blogodogo-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
