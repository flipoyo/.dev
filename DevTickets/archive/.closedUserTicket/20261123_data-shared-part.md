Owner, 2026-11-23, in conversation, after comparing the `data-repo` tickets with the HydrologicalTwin POC DevPlan (`20261118_DevPlan_HydrologicalTwin_POC.md`):

*"I would start developing what is shared among the 2, and then update the DevPlan accordingly, to keep track of what we did and of what it is still missing. For instance I would not implement the DVC (yet), or the DataLeaf."*

*"I agree with you that the DVC - with the server connection can be left for later."*

*"I would edit only the ones related to the shared part."* Then, on the proposal: *"perfect do that then, split but do not implement please"*.

What the proposal was, and what the owner accepted:
- The declaration is `data = { backend = "dvc" }`, a nested table.
- `service` and `data_paths` are reserved, not implemented.
- DataArchitecture, DataSchema and DataBackendContract move to pile 1.
- DataBackendContract is split, and its DVC half becomes DvcBackend in pile 2.
- DataAuthoring, DataMaterialisation, DataPublication and DataAcceptance are not edited, except for link repairs.
- The disagreements with the DevPlan are listed in DataArchitecture for NF, undecided.
- The DevPlan gets a done/remaining table for the Data class.
- Nothing is implemented.
