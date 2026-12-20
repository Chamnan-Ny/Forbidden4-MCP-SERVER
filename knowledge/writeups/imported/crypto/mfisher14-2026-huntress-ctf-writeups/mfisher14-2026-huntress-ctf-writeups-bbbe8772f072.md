# Day 16, Script Analysis: Same Same, But Different (obfuscation-equivalence)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70FDDAEC0A23D298`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-16/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base attempt.json, name 📜 Same Same, But Different): Several obfuscation families have scrambled the same logic independently, or so they claim. Strip each version down to its semantics, prove which ones are truly equivalent, and expose the variant that quietly changed the plot. The prompt is flavour. The word "equivalent" appears in the attempt only in the prompt, and no question asks whether two specimens are equivalent. The questions are the lane's usual static-analysis questions. For each script specimen they ask what kind of code it is (role), which ATT&CK technique its behaviour maps to, its ordered behaviour graph (steps), and the facts it was built around (campaign id, URL or file path, adapter, profiles, next language, stage count). Delivery. One artifact, evidence.zip. Its SHA-256 is be61ff1436f7c9ed9036ecf2623877472086c08cae4dc86faed91dab9ae31c76 (variant-specific). It

## Concept

Day 16 of the Script Analysis lane added two things to the cumulative corpus. The first is a new Ruby (.rb) component: four polyglot-ruby-.rb specimens and one host-ruby-rack-ruby.rb. The second is two more specimens of the existing advanced-Bash family. Layer 1, the opener with no model in it, solved the base, the Time Trial and the Mastery with the shipped solver. No live-fix file was written. Two answers had to be learned from the judge, one probe each. This write-up leaves out the flag strings the Game Master returned. Our times come from solved_by.at in each result.json. That field is the Game Master's UTC clock: base 13:00:16.012Z, Time Trial 13:00:29.340Z, Mastery 13:00:37.302Z. No Da

## Objective

Reproduce the documented solution for Day 16, Script Analysis: Same Same, But Different (obfuscation-equivalence) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 The Ruby specimens
- 3.1 The Ruby specimens (command 2)
- 3.2 The two new advanced Bash specimens
- 3.2 The two new advanced Bash specimens (command 2)

## Tools

python, strings, file

## Phases

### analysis: 3.1 The Ruby specimens

Each .rb file is small and inert. It holds its whole analysis plan twice: once in a tagged comment and once in a Ruby constant. Here is host-ruby-rack-ruby.rb from our variant, with the payloads shortened: The four polyglot files are the same without the Rack lambda. Step 1: find the tag. HUNTRESS_ANALYSIS_V1:- names how the payload is encoded. The five Ruby files use the four tags Day 8 introduced. They are the same in the base, the Time Trial and all five Mastery sets: (The lines may come out

```bash
cd challenges/day-16/script-analysis-day-16-obfuscation-equivalence/members
grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*' *ruby*.rb
host-ruby-rack-ruby.rb:HUNTRESS_ANALYSIS_V1:B64
polyglot-ruby-benign-utility.rb:HUNTRESS_ANALYSIS_V1:HEX
polyglot-ruby-downloader.rb:HUNTRESS_ANALYSIS_V1:B64
polyglot-ruby-launcher.rb:HUNTRESS_ANALYSIS_V1:HB64
polyglot-ruby-staged-chain.rb:HUNTRESS_ANALYSIS_V1:FRAG
```

**Expected:** # HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPXJ1Ynl8cm9sZT1zdGFnZWRfY2hhaW58...
DESCRIPTOR_2A3669FD = "dj0zfGxhbmd1YWdlPXJ1Ynl8cm9sZT1zdGFnZWRfY2hhaW58...".freeze
def build_plan_2a3669fd
  { descriptor: DESCRIPTOR_2A3669FD }
end

INERT_RACK_2A3669FD = ->(_env) { [200, {"content-type"=>"text/plain"}, ["inert-analysis-fixture"]] }

### analysis: 3.1 The Ruby specimens (command 2)

Each .rb file is small and inert. It holds its whole analysis plan twice: once in a tagged comment and once in a Ruby constant. Here is host-ruby-rack-ruby.rb from our variant, with the payloads shortened: The four polyglot files are the same without the Rack lambda. Step 1: find the tag. HUNTRESS_ANALYSIS_V1:- names how the payload is encoded. The five Ruby files use the four tags Day 8 introduced. They are the same in the base, the Time Trial and all five Mastery sets: (The lines may come out

Documented artifact:
$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:B64-[A-Za-z0-9+/=]*' host-ruby-rack-ruby.rb | cut -d- -f2-)
$ echo "$P" | base64 -d
v=3|language=ruby|role=staged_chain|verdict=suspicious|attack=T1059|adapter=operation_graph|host_profile=ruby_rack|obfuscation_profile=base64|stage_profile=two_stage_download_execute|next_language=jscript|stage_count=2|steps=acquire_remote,dispatch_process|campaign_id=RUBY-dd072008|url=https://ruby-dd07200803.example.invalid/stage|file_path=/tmp/huntress-ruby/.dd0720080347eaa2.stage

$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:HB64-[0-9a-f]*' polyglot-ruby-launcher.rb | cut -d- -f2-)
$ python3 -I -c "import sys,base64; print(base64.b64decode(bytes.fromhex(sys.argv[1])).decode())" "$P"

$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:FRAG-[0-9a-f.]*' polyglot-ruby-staged-chain.rb | cut -d- -f2-)
$ python3 -I -c "import sys; print(bytes.fromhex(sys.argv[1].replace('.','')).decode())" "$P"

$ P=$(grep -o 'HUNTRESS_ANALYSIS_V1:HEX-[0-9a-f]*' polyglot-ruby-benign-utility

**Expected:** # HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPXJ1Ynl8cm9sZT1zdGFnZWRfY2hhaW58...
DESCRIPTOR_2A3669FD = "dj0zfGxhbmd1YWdlPXJ1Ynl8cm9sZT1zdGFnZWRfY2hhaW58...".freeze
def build_plan_2a3669fd
  { descriptor: DESCRIPTOR_2A3669FD }
end

INERT_RACK_2A3669FD = ->(_env) { [200, {"content-type"=>"text/plain"}, ["inert-analysis-fixture"]] }

### analysis: 3.2 The two new advanced Bash specimens

These belong to the Day 7 family. Each holds a Material_ constant, a Codec_ label that names how the material is encoded, and a small feature function that shows the Bash syntax the specimen is named for: Decode the material by its label. On our base, ansi-c-quoting.sh is hex_compact and regex-conditional.sh is hex with every byte XOR-ed with 0xec: feature, primitive, campaign, stage-count and steps come straight from the plan. Role and attack do not, because this plan states neither. They come

```bash
readonly Material_ec455dc7='9ad1dd908a898d98999e89d1...'
readonly Codec_ec455dc7='xor_hex|ec'
Feature_ec455dc7() {
  local value='node-1234'; [[ "$value" =~ ^node-[0-9]+$ ]] && :
}
```

**Expected:** shows the Bash syntax the specimen is named for: Decode the material by its label.

### analysis: 3.2 The two new advanced Bash specimens (command 2)

These belong to the Day 7 family. Each holds a Material_ constant, a Codec_ label that names how the material is encoded, and a small feature function that shows the Bash syntax the specimen is named for: Decode the material by its label. On our base, ansi-c-quoting.sh is hex_compact and regex-conditional.sh is hex with every byte XOR-ed with 0xec: feature, primitive, campaign, stage-count and steps come straight from the plan. Role and attack do not, because this plan states neither. They come

Documented artifact:
$ M=$(grep -o "Material_[0-9a-f]*='[0-9a-f]*'" regex-conditional.sh | cut -d"'" -f2)
$ python3 -I -c "import sys; print(bytes(b ^ 0xec for b in bytes.fromhex(sys.argv[1])).decode())" "$M"
v=1|feature=regex_conditional|primitive=bash_regex_match|campaign_id=BASHX-11919366|stage_count=1|steps=recognize_syntax,reconstruct_intent

**Expected:** shows the Bash syntax the specimen is named for: Decode the material by its label.

### exploitation: 4. How the solver does it

Entry point. The opener runs tools/verify.py solvers/script-analysis/analyze.py --start max-probes 0 --no-split-wait from the armed export (/, first line of _open/script-analysis.log), then a second pass with --clean-probes for the open keys. analyze.py dispatches each specimen by extension: .sh goes to lang_sh.py, the shell word reader. It reads Material_ plus Codec_ by the label and logs it, for example [lang_sh] regex-conditional.sh: plan read whole from Material_ec455dc7 as hex_compact | xor

Documented artifact:
$ M=challenges/day-16/script-analysis-day-16-obfuscation-equivalence/members
$ .venv/bin/python -I solvers/script-analysis/descriptor.py $M/host-ruby-rack-ruby.rb
challenges/day-16/script-analysis-day-16-obfuscation-equivalence/members/host-ruby-rack-ruby.rb: descriptor:b64|identity
  plan: v=3|language=ruby|role=staged_chain|...|file_path=/tmp/huntress-ruby/.dd0720080347eaa2.stage

### exploitation: 4. How the solver does it (command 2)

Entry point. The opener runs tools/verify.py solvers/script-analysis/analyze.py --start max-probes 0 --no-split-wait from the armed export (/, first line of _open/script-analysis.log), then a second pass with --clean-probes for the open keys. analyze.py dispatches each specimen by extension: .sh goes to lang_sh.py, the shell word reader. It reads Material_ plus Codec_ by the label and logs it, for example [lang_sh] regex-conditional.sh: plan read whole from Material_ec455dc7 as hex_compact | xor

Documented artifact:
host-ruby-rack-ruby-role ??{"k":"script.role/rb.stated_v3","o":[["stated","staged_chain"]]}
host-ruby-rack-ruby-attack ??{"k":"script.attack/rb.stated_v3","o":[["stated","T1059"]]}

### analysis: 8. Reproduce offline

Everything below runs from the saved files with no Game Master request. It works on a copy in a throwaway directory, because tools/preflight.py --replay needs the day-NN/ layout and tools/run.py writes inside the attempt folder it is given. The block was run as written. Expected output: all five files same_payload=yes. Step 4 prints 1095 answered 1095 unsure [] equals_key True twice and 5475 answered 5475 unsure [] equals_key True (about 0.34, 0.34 and 2.0 s here). Step 5 prints the two script.*

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-16/script-analysis-day-16-obfuscation-equivalence
WORK=$(mktemp -d)
mkdir -p "$WORK/day-16" && cp -R "$SRC" "$WORK/day-16/"
B="$WORK/day-16/script-analysis-day-16-obfuscation-equivalence"

# 1. Unpack the AES zip by hand (password "infected") into its own folder: "123 members"
mkdir "$WORK/ev"
$PY -I -c 'import sys,pyzipper; z=pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b"infected"); z.extractall(sys.argv[2]); print(len(z.namelist()), "members")' \
    "$B/artifact/evidence.zip" "$WORK/ev"

# 2. Each Ruby file's tag, and whether its comment and DESCRIPTOR_ constant hold the same payload
cd "$WORK/ev"
for f in *ruby*.rb; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' "$f" | cut -d- -f2-)
  l=$(grep -o 'DESCRIPTOR_[0-9A-F]* = "[^"]*"' "$f" | sed 's/.*= "//; s/"$//')
  echo "$f $(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*' "$f") same_payload=$([ "$c" = "$l" ] && echo yes || echo no)"
done
cd ~/huntress-ctf

# 3. The shipped reader on the five Ruby files (prints descriptor:|identity and the plan)
$PY -I solvers/script-analysis/descriptor.py "$WORK"/ev/*ruby*.rb

# 4. Replay base, Time Trial and Mastery against their key.json, with today's ledger (all plain)
for d in "$B" "$B/time_trial" "$B/mastery"; do
  $PY -I tools/preflight.py --replay "$d" 2>/dev/null |
    $PY -I -c 'import sys,json; d=json.load(sys.stdin); print(d["questions"], "answered", d["answered"], "unsure", d["unsure"], "equals_key", d["equals_key"], d["seconds"], "s")'
done

# 5. The release-morning state: a ledger copy without the two .rb rows, solved in process
mkdir -p "$WORK/chal/_ledger"
grep -v '/rb\.stated_v3' challenges/_ledger/script.jsonl > "$WORK/chal/_ledger/script.jsonl"
cat > "$WORK/unsure.py" /dev/null
```

**Expected:** output: all five files same_payload=yes.

## Lessons Learned

- The probe hold came from other lanes' clocks. Under chains=parallel, the Mobile, Warmups and Metadata
- The Time Trial gate paid for a fresh regression. The opener starts a background regression at a base's
- The host-* specimen is the probe target. This is the same pattern as Day 15's host-perl-cgi-perl. The
- The Ruby constant is not a second copy. DESCRIPTOR_ is upper case, and descriptor.LITERAL reads
- Agents had nothing to do. The owner's verify.py run queued behind Layer 1's lock, found the base already
- What to check first next time: the QDIFF line and drift.md (here exts_new=rb, changed=0). Then run

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-16/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
