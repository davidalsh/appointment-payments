from domain.container import container

container.wire(
    modules=[
        "api.appointments.views",
        "api.payments.views",
    ]
)
