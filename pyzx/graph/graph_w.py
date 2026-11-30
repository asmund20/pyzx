# PyZX - Python library for quantum circuit rewriting
#       and optimization using the ZX-calculus
# Copyright (C) 2026 - Åsmund Olai Sand-Larsen

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

#   http://www.apache.org/licenses/LICENSE-2.0

# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from typing import override

from .graph_s import GraphS


class GraphW(GraphS):
    backend = "while"

    def __init__(self):
        super().__init__()
        self.nestedness: dict[int, int] = {}
        self.while_controls: set[int] = set()

    @override
    def set_nestedness(self, vertex: int, nestedness: int) -> None:
        """Sets the nestedness of the vertex to the given value"""
        self.nestedness[vertex] = nestedness

    @override
    def set_is_while_control(self, vertex: int, is_while_control: bool = True):
        """Sets the while control status of the vertex to the given value"""
        if is_while_control:
            self.while_controls.add(vertex)
        else:
            self.while_controls.discard(vertex)
