# Telechat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3EE731AA7DA9042`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Web/Telechat/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Telechat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Telechat is a revolutionary electron application that lets you talk live with AIs. Need help? Report it to our superior AI, who'll take care of it - no more humans, no more problems ? PS: You will find enclosed with this challenge an explanatory note for deployment. Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Concept

Telechat is a revolutionary electron application that lets you talk live with AIs. Need help? Report it to our superior AI, who'll take care of it - no more humans, no more problems ? PS: You will find enclosed with this challenge an explanatory note for deployment. Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Objective

Reproduce the documented solution for Telechat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

python, file, strace

## Phases

### analysis: Write Up

This challenge involves an electron application and a nodejs backend server, the goal is to execute /getflag in order to get the flag. The electron application is basically an interface with multiple options, players can start a conversation with "AI bot" or "Report bot". When a conversation is opened with a "Report bot", players must send an uuid corresponding a conversation to be review by the bot. Moreover, all protections are activated and nodeIntegration is set to false. In this challenge,

```js
window.electron.activate_check((res) => {
    if(res) {
        setInterval(function(){
            window.electron.check((data) => {
                createConversation("BOT REVIEW", data);
            });
        },1000) 
    }
})
```

**Expected:** function sanitize(str) {
    return str.replace(/[^a-zA-Z0-9]/g, '');
}
[...]
await db.run('INSERT INTO messages (message, conv_id) VALUES (?, ?)', sanitize(message), conv_id);
[...]
...
const uuidRegex = /^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;
[...]
function sendMessage() {
    if (currentConversation && messageInput.value) {
        if(currentConversation.report == 1 && !uuidRegex.test(messageInput.value)) {
            alert("You must provide here the conversation UUID you want to report.");
            return;
        } else {
            socket.emit('message', {uuid: currentConversation.id, message: messageInput.value, report: currentConversation.report});
        }

        currentConversation.messages.push({bot: 0, message: messageInput.value});
        messageInput.value = '';
        renderMessages();
    }
}
...
[...]
io_user.on('connection', (socket) => {
    socket.on('message', async ({ report, uuid, message }) => {
        if (report == 1) {
            socket.emit('response', 'We are reviewing your report...');
            spawnSync("xdg-open",[`telechat://review/${message}`]);
            socket.emit('response', 'Our analysis

### analysis: Write Up (command 2)

This challenge involves an electron application and a nodejs backend server, the goal is to execute /getflag in order to get the flag. The electron application is basically an interface with multiple options, players can start a conversation with "AI bot" or "Report bot". When a conversation is opened with a "Report bot", players must send an uuid corresponding a conversation to be review by the bot. Moreover, all protections are activated and nodeIntegration is set to false. In this challenge,

```js
function renderMessages() {
    if (!currentConversation) return;
    messagesDiv.innerHTML = '';
    currentConversation.messages.forEach(msg => {
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message-bubble';
        msgDiv.innerHTML = msg.message;

        if (msg.bot) {
            msgDiv.classList.add('bot-message');
        } else {
            msgDiv.classList.add('user-message');
        }

        messagesDiv.appendChild(msgDiv);
    });
}
```

**Expected:** function sanitize(str) {
    return str.replace(/[^a-zA-Z0-9]/g, '');
}
[...]
await db.run('INSERT INTO messages (message, conv_id) VALUES (?, ?)', sanitize(message), conv_id);
[...]
...
const uuidRegex = /^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;
[...]
function sendMessage() {
    if (currentConversation && messageInput.value) {
        if(currentConversation.report == 1 && !uuidRegex.test(messageInput.value)) {
            alert("You must provide here the conversation UUID you want to report.");
            return;
        } else {
            socket.emit('message', {uuid: currentConversation.id, message: messageInput.value, report: currentConversation.report});
        }

        currentConversation.messages.push({bot: 0, message: messageInput.value});
        messageInput.value = '';
        renderMessages();
    }
}
...
[...]
io_user.on('connection', (socket) => {
    socket.on('message', async ({ report, uuid, message }) => {
        if (report == 1) {
            socket.emit('response', 'We are reviewing your report...');
            spawnSync("xdg-open",[`telechat://review/${message}`]);
            socket.emit('response', 'Our analysis

### analysis: Write Up (command 3)

This challenge involves an electron application and a nodejs backend server, the goal is to execute /getflag in order to get the flag. The electron application is basically an interface with multiple options, players can start a conversation with "AI bot" or "Report bot". When a conversation is opened with a "Report bot", players must send an uuid corresponding a conversation to be review by the bot. Moreover, all protections are activated and nodeIntegration is set to false. In this challenge,

```js
//preload.js
[...]
ipcRenderer.on('deeplink', (_, url) => {
    let content = url.split("telechat://")[1];
    let action = content.split("/")[0];
    if(action == "review") {
        uuid_reported = content.split("review/")[1];
    }
});

contextBridge.exposeInMainWorld('electron', {
    api_url: process.env.API_URL,
    check: (callback) => {
        if(uuid_reported != "") {
            callback(uuid_reported);
            uuid_reported = "";
        }
    },
    activate_check: (callback) => {
        callback(process.env.BOT_REVIEW);
    }
});
[...]
```

**Expected:** function sanitize(str) {
    return str.replace(/[^a-zA-Z0-9]/g, '');
}
[...]
await db.run('INSERT INTO messages (message, conv_id) VALUES (?, ?)', sanitize(message), conv_id);
[...]
...
const uuidRegex = /^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;
[...]
function sendMessage() {
    if (currentConversation && messageInput.value) {
        if(currentConversation.report == 1 && !uuidRegex.test(messageInput.value)) {
            alert("You must provide here the conversation UUID you want to report.");
            return;
        } else {
            socket.emit('message', {uuid: currentConversation.id, message: messageInput.value, report: currentConversation.report});
        }

        currentConversation.messages.push({bot: 0, message: messageInput.value});
        messageInput.value = '';
        renderMessages();
    }
}
...
[...]
io_user.on('connection', (socket) => {
    socket.on('message', async ({ report, uuid, message }) => {
        if (report == 1) {
            socket.emit('response', 'We are reviewing your report...');
            spawnSync("xdg-open",[`telechat://review/${message}`]);
            socket.emit('response', 'Our analysis

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Web/Telechat/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Telechat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
