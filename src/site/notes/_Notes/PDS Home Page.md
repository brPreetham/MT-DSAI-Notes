---
{"dg-publish":true,"permalink":"/notes/pds-home-page/","tags":["gardenEntry"],"dg-note-properties":{"publish":true,"slug":"ZpKPZxFSt1"}}
---

```base
views:
  - type: list
    name: Digital Garden TOC
    filters:
      and:
        - Subject.contains("PDS")
        - '!Module.contains("00.Tasks")'
        - '!Module.contains("None")'
    groupBy:
      property: Module
      direction: ASC
    order:
      - file.name
    sort:
      - property: Module
        direction: ASC
      - property: SubModule
        direction: ASC
      - property: Session
        direction: ASC
    indentProperties: true
    markers: number

```
