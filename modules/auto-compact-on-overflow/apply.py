#!/usr/bin/env python3
from pathlib import Path
import sys


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old in text:
        return text.replace(old, new, 1)
    if new in text:
        print(f"[auto-compact-on-overflow] already applied: {label}")
        return text
    raise SystemExit(f"[auto-compact-on-overflow] anchor not found: {label}")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: apply.py <index-*.js>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    text = path.read_text()

    if "function oab(e){" not in text or "async function sab(e){" not in text:
        text = replace_once(
            text,
            "function Zaa(e){if(!e||typeof e!=`object`)return`附件`;let t=typeof e.name==`string`&&e.name.trim()?e.name.trim():``;return t||`附件`}",
            "function oab(e){let t=String(e?.message||e||``).toLowerCase();return t.includes(`context overflow`)||t.includes(`context length exceeded`)||t.includes(`maximum context length`)||t.includes(`prompt is too long`)||t.includes(`context window`)&&t.includes(`exceed`)||t.includes(`request_too_large`)||t.includes(`context_window_exceeded`)||t.includes(`上下文过长`)||t.includes(`上下文超出`)||t.includes(`超出最大上下文`)||t.includes(`请压缩上下文`)}async function sab(e){if(!e?.client||!e.connected||!e.sessionKey)return!1;try{return e.compactionStatus={active:!0,startedAt:Date.now(),completedAt:null},await e.client.request(`sessions.compact`,{key:e.sessionKey}),e.compactionStatus={active:!1,startedAt:e.compactionStatus?.startedAt??Date.now(),completedAt:Date.now()},typeof e.resetToolStream==`function`&&e.resetToolStream(),typeof e.resetChatScroll==`function`&&e.resetChatScroll(),!0}catch{return e.compactionStatus=null,!1}}function Zaa(e){if(!e||typeof e!=`object`)return`附件`;let t=typeof e.name==`string`&&e.name.trim()?e.name.trim():``;return t||`附件`}",
            "helper-anchor",
        )
    else:
        print("[auto-compact-on-overflow] already applied: helper-anchor")

    text = replace_once(
        text,
        "try{return await e.client.request(`chat.send`,{sessionKey:e.sessionKey,message:c,deliver:!1,idempotencyKey:l,attachments:u}),l}catch(t){let n=ih(t);return e.chatRunId=null,e.chatStream=null,e.chatStreamStartedAt=null,e.lastError=n,e.chatMessages=[...e.chatMessages,{role:`assistant`,content:[{type:`text`,text:`Error: `+n}],timestamp:Date.now()}],null}finally{e.chatSending=!1}}",
        "try{return await e.client.request(`chat.send`,{sessionKey:e.sessionKey,message:c,deliver:!1,idempotencyKey:l,attachments:u}),l}catch(t){let n=ih(t);if(oab(t)){let r=await sab(e);if(r)try{typeof e.loadAssistantIdentity==`function`&&await e.loadAssistantIdentity(),typeof e.requestUpdate==`function`&&e.requestUpdate()}catch{}return e.chatRunId=null,e.chatStream=null,e.chatStreamStartedAt=null,e.lastError=r?`检测到上下文超限，已自动执行 compact。请重新发送上一条消息。`:n,e.chatMessages=[...e.chatMessages,{role:`assistant`,content:[{type:`text`,text:r?`检测到上下文超限，已自动压缩上下文。请重新发送上一条消息。`:`Error: `+n}],timestamp:Date.now()}],null}return e.chatRunId=null,e.chatStream=null,e.chatStreamStartedAt=null,e.lastError=n,e.chatMessages=[...e.chatMessages,{role:`assistant`,content:[{type:`text`,text:`Error: `+n}],timestamp:Date.now()}],null}finally{e.chatSending=!1}}",
        "send-handler-anchor",
    )

    path.write_text(text)
    print(f"[auto-compact-on-overflow] patched: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
