import wandb as wb
api = wb.Api()
reg = api.create_registry(
    name="motions",
    visibility='organization',
    organization='phuang305-hkust-org',
    description='Reference motions for mjlab tracking',
    artifact_types=['motions'],
)

print('name      =', reg.name)
print('full_name =', reg.full_name)
print('entity    =', reg.entity)
print('org       =', reg.organization)