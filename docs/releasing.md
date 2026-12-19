# Release checklist

Versions use three numbers, `MAJOR.MINOR.PATCH`. People copy these files into their bots, so what counts is whether they need to do something after the change.

| Change | Number | Examples |
|---|---|---|
| People must act, or a bot behaves differently with their data, money or approvals | MAJOR | A global rule changes, a required file or section is renamed, a preset is removed |
| Something new that does not affect what already worked | MINOR | A preset, a skill, a translation, a workflow |
| A correction | PATCH | A typo, a broken link, a clearer sentence |

Before `1.0.0`, changes of the first type raise the MINOR number.

## Before

- [ ] CI passes on `main`.
- [ ] `make check` and `make secrets` pass in a fresh clone.
- [ ] I read the diff since the last version, looking for private data.
- [ ] `CHANGELOG.md` has the changes under the new version and its date, and says what people must do.
- [ ] The READMEs and guides say the same in all their languages. The check compares structure, not meaning.
- [ ] The README matches what the configurator does today, above all the data it asks for.
- [ ] If there are evaluation results, they say the date, the model, the version and the number of runs. If there are none, the release notes say so.

## Publish

- [ ] On GitHub, open Releases, choose "Draft a new release" and create the tag on `main`, such as `v0.1.0`. If you have a signing key, you can push a signed tag first and choose it there.
- [ ] Paste the text from `CHANGELOG.md`, with full links, and publish.

## After

- [ ] Open the published release without signing in, and check the links and images.
- [ ] Add an empty "Unreleased" section to `CHANGELOG.md`.

## If something went wrong

- **A mistake:** publish a new PATCH version. Do not move or reuse a tag.
- **Private data or a key:** change the key first. Then follow [SECURITY.md](../SECURITY.md). Deleting the release does not remove the copies people already have.
