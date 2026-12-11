# Privacy and data handling

The browser application generates its default sample locally. Optional images are read with the browser file picker and decoded in memory. There is no upload endpoint, authentication, analytics, camera access, remote processing or automatic image persistence. The app uses a content security policy denying network connections, media and workers. The repository link is an intentional external navigation when clicked. GitHub Pages itself may retain hosting/access logs under GitHub's own policies.

| Material | Handling |
|---|---|
| Procedural input | Generated from deterministic mathematical shapes and textures |
| Local image input | Decoded, resampled and retained as a session-local RGB array |
| Processed image | Canvas preview and calculated measurements |
| Export | Explicit PNG download requested by the user |
| MATLAB/Octave codec files | Temporary PNG/JPEG files, cleaned up with onCleanup |

File size is bounded before decoding; dimensions are checked only after decoding. These checks are not a complete defense against crafted codec payloads. Use trusted images and keep browsers and native codecs patched. Refreshing clears browser session state; exported files remain wherever the user saves them. Do not submit private images or original archive material to public issues. See [security policy](../SECURITY.md).
