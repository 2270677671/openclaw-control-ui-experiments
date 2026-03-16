#!/usr/bin/env python3
from pathlib import Path
import sys


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old in text:
        return text.replace(old, new, 1)
    if new in text:
        print(f"[generic-file-upload] already applied: {label}")
        return text
    raise SystemExit(f"[generic-file-upload] anchor not found: {label}")


def patch_js(path: Path) -> None:
    text = path.read_text()

    if "Ua=`*/*`" not in text or "function zaa(e){" not in text or "function nab(e){" not in text:
        text = replace_once(
            text,
            "Ua=`image/*`;function Wa(e){return typeof e==`string`&&e.startsWith(`image/`)}var Ga=`openclaw:deleted:`",
            "Ua=`*/*`;function Wa(e){return typeof e==`string`&&e.trim().length>0}function zaa(e){return typeof e==`string`&&e.startsWith(`image/`)}function eab(e){return typeof e==`string`&&(/^(text\\/|application\\/(json|xml|javascript|x-javascript|typescript|x-typescript|x-sh|yaml|x-yaml|toml))/i.test(e)||/(markdown|csv|ndjson)/i.test(e))}function tab(e){return typeof e==`string`&&/\\.(txt|md|markdown|json|jsonl|csv|tsv|yaml|yml|toml|xml|html|css|js|jsx|ts|tsx|py|java|c|cc|cpp|h|hpp|rs|go|sh|bash|zsh|sql|log|ini|cfg|conf)$/i.test(e)}function nab(e){return!!e&&(eab(e.mimeType)||tab(e.name||``))}function rab(e){try{return decodeURIComponent(escape(atob(e)))}catch{return atob(e)}}function iab(e,t=12000){try{let n=uh(e?.dataUrl);if(!n)return``;let r=rab(n.content);return r.length>t?`${r.slice(0,t)}\\n\\n[已截断，共 ${r.length} 字符]`:r}catch{return``}}function Zaa(e){if(!e||typeof e!=`object`)return`附件`;let t=typeof e.name==`string`&&e.name.trim()?e.name.trim():``;return t||`附件`}function Qaa(e){let t=typeof e==`number`&&Number.isFinite(e)?Math.max(0,e):0;return t<1024?`${t} B`:t<1048576?`${(t/1024).toFixed(1).replace(/\\.0$/,``)} KB`:`${(t/1048576).toFixed(1).replace(/\\.0$/,``)} MB`}var Ga=`openclaw:deleted:`",
            "js-upload-helpers",
        )
    else:
        print("[generic-file-upload] already applied: js-upload-helpers")

    if "[已内联文本附件]" not in text or "type:zaa(t.mimeType)?`image`:`file`" not in text:
        text = replace_once(
            text,
            "async function mh(e,t,n){if(!e.client||!e.connected)return null;let r=t.trim(),i=n&&n.length>0;if(!r&&!i)return null;let a=Date.now(),o=[];if(r&&o.push({type:`text`,text:r}),i)for(let e of n)o.push({type:`image`,source:{type:`base64`,media_type:e.mimeType,data:e.dataUrl}});e.chatMessages=[...e.chatMessages,{role:`user`,content:o,timestamp:a}],e.chatSending=!0,e.lastError=null;let s=Ym();e.chatRunId=s,e.chatStream=``,e.chatStreamStartedAt=a;let c=i?n.map(e=>{let t=uh(e.dataUrl);return t?{type:`image`,mimeType:t.mimeType,content:t.content}:null}).filter(e=>e!==null):void 0;try{return await e.client.request(`chat.send`,{sessionKey:e.sessionKey,message:r,deliver:!1,idempotencyKey:s,attachments:c}),s}catch(t){let n=ih(t);return e.chatRunId=null,e.chatStream=null,e.chatStreamStartedAt=null,e.lastError=n,e.chatMessages=[...e.chatMessages,{role:`assistant`,content:[{type:`text`,text:`Error: `+n}],timestamp:Date.now()}],null}finally{e.chatSending=!1}}",
            "async function mh(e,t,n){if(!e.client||!e.connected)return null;let r=t.trim(),i=n&&n.length>0;if(!r&&!i)return null;let a=Date.now(),o=[],s=[],c=r;if(r&&o.push({type:`text`,text:r}),i)for(let e of n)if(zaa(e.mimeType))o.push({type:`image`,source:{type:`base64`,media_type:e.mimeType,data:e.dataUrl}});else{let t=`[附件] ${Zaa(e)} (${e.mimeType||`application/octet-stream`}, ${Qaa(e.size)})`;o.push({type:`text`,text:t});if(nab(e)){let n=iab(e);n&&(s.push(`文件名: ${Zaa(e)}\\n类型: ${e.mimeType||`application/octet-stream`}\\n内容:\\n\\n${n}`),o.push({type:`text`,text:`[已内联文本附件] ${Zaa(e)}`}))}}s.length&&(c=`${r}${r?`\\n\\n`:``}${s.map((e,t)=>`--- 附件文本 ${t+1} ---\\n${e}`).join(`\\n\\n`)}`);e.chatMessages=[...e.chatMessages,{role:`user`,content:o,timestamp:a}],e.chatSending=!0,e.lastError=null;let l=Ym();e.chatRunId=l,e.chatStream=``,e.chatStreamStartedAt=a;let u=i?n.map(e=>{let t=uh(e.dataUrl);return t?{type:zaa(t.mimeType)?`image`:`file`,mimeType:t.mimeType,content:t.content,name:Zaa(e),size:typeof e.size==`number`?e.size:0}:null}).filter(e=>e!==null):void 0;try{return await e.client.request(`chat.send`,{sessionKey:e.sessionKey,message:c,deliver:!1,idempotencyKey:l,attachments:u}),l}catch(t){let n=ih(t);return e.chatRunId=null,e.chatStream=null,e.chatStreamStartedAt=null,e.lastError=n,e.chatMessages=[...e.chatMessages,{role:`assistant`,content:[{type:`text`,text:`Error: `+n}],timestamp:Date.now()}],null}finally{e.chatSending=!1}}",
            "js-send-handler",
        )
    else:
        print("[generic-file-upload] already applied: js-send-handler")

    path.write_text(text)
    print(f"[generic-file-upload] patched js: {path}")


def patch_css(path: Path) -> None:
    text = path.read_text()
    if ".chat-attachment-thumb.is-file" not in text or ".chat-attachment-file__name" not in text:
        text = replace_once(
            text,
            ".chat-attachments-preview{flex-wrap:wrap;gap:8px;margin-bottom:8px;display:flex}.chat-attachment-thumb{border-radius:var(--radius-sm);border:1px solid var(--border);width:60px;height:60px;position:relative;overflow:hidden}.chat-attachment-thumb img{object-fit:cover;width:100%;height:100%}.chat-attachment-remove{color:#fff;cursor:pointer;background:#0009;border:none;border-radius:50%;justify-content:center;align-items:center;width:18px;height:18px;font-size:12px;line-height:1;display:flex;position:absolute;top:2px;right:2px}.chat-attachment-file{text-overflow:ellipsis;white-space:nowrap;color:var(--muted);align-items:center;gap:4px;padding:4px;font-size:.72rem;display:flex;overflow:hidden}.agent-chat__file-input{display:none}",
            ".chat-attachments-preview{flex-wrap:wrap;gap:8px;margin-bottom:8px;display:flex}.chat-attachment-thumb{border-radius:var(--radius-sm);border:1px solid var(--border);width:60px;height:60px;position:relative;overflow:hidden}.chat-attachment-thumb.is-file{background:var(--secondary);align-items:flex-end;width:180px;padding:8px;display:flex}.chat-attachment-thumb img{object-fit:cover;width:100%;height:100%}.chat-attachment-remove{color:#fff;cursor:pointer;background:#0009;border:none;border-radius:50%;justify-content:center;align-items:center;width:18px;height:18px;font-size:12px;line-height:1;display:flex;position:absolute;top:2px;right:2px}.chat-attachment-file{min-width:0;color:var(--muted);gap:3px;width:100%;padding:0;font-size:.72rem;display:grid;overflow:hidden}.chat-attachment-file__name{text-overflow:ellipsis;white-space:nowrap;color:var(--text);font-size:.78rem;font-weight:600;overflow:hidden}.chat-attachment-file__meta{text-overflow:ellipsis;white-space:nowrap;overflow:hidden}.agent-chat__file-input{display:none}",
            "css-file-card",
        )
    else:
        print("[generic-file-upload] already applied: css-file-card")

    path.write_text(text)
    print(f"[generic-file-upload] patched css: {path}")


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: apply.py <index-*.js> <index-*.css>", file=sys.stderr)
        return 2
    patch_js(Path(sys.argv[1]))
    patch_css(Path(sys.argv[2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
