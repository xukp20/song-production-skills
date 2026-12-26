# Portable display cues (v1)
The document is JSON: `{"version":1,"duration_ms":5000,"cues":[...]}`.
Each cue has a unique non-empty `id`, `start_ms` inclusive, `end_ms` exclusive, ordered non-overlapping within duration; `columns` contains one or two entries. Each column has optional `role` and `lines`: objects with language (BCP-47-like non-empty tag) and text (one or more lines separated by newline). Empty lines array means a temporarily empty lane; at least one column must have visible text. Preserve column ordering in a duet. These are display times, not evidence of acoustic onsets. Example uses invented test text:

    {"version":1,"duration_ms":5000,"cues":[
      {"id":"test-1","start_ms":100,"end_ms":2100,"columns":[
        {"role":"Narrator","lines":[{"language":"en","text":"The room is quiet."},{"language":"zh","text":"房间很安静。"}]}]},
      {"id":"test-2","start_ms":2200,"end_ms":4900,"columns":[
        {"role":"A","lines":[{"language":"en","text":"I am here."}]},
        {"role":"B","lines":[{"language":"en","text":"I can hear you."}]}]}
    ]}

Keep acoustic timing, source references, translation status, and role confidence in upstream segment/role records. This small interchange contract does not require all skills or a central project manifest. Renderer can consume it without audio processing.
