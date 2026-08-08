from comfy_api.latest import ComfyExtension, io
from typing_extensions import override


class ConductorTest(io.ComfyNode):

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="ConductorTest",
            display_name="Conductor Test",
            category="Conductor",
            description="A minimal Conductor Node 2.0 integration test.",
            outputs=[],
        )

    @classmethod
    def execute(cls) -> io.NodeOutput:
        return io.NodeOutput()


class ConductorExtension(ComfyExtension):

    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [
            ConductorTest,
        ]


async def comfy_entrypoint() -> ConductorExtension:
    return ConductorExtension()