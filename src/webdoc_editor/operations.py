"""
Operation Model: insert, delete, format.
Supports local application and preparation for merge (OT/CRDT).
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Optional, Literal
import time

OpType = Literal["insert", "delete", "format"]

@dataclass
class Operation:
    type: OpType
    position: int
    length: int = 0
    content: str = ""
    attributes: Optional[Dict[str, Any]] = None
    client_id: str = "dummy-client"
    timestamp: float = 0.0
    block_index: int = 0

    def __post_init__(self):
        if self.timestamp == 0.0:
            self.timestamp = time.time()

class OperationManager:
    def __init__(self, client_id: str = "dummy-client-id"):
        self.client_id = client_id
        self.history: list[Operation] = []

    def create_insert(self, block_index: int, position: int, content: str, attributes: Optional[Dict[str, Any]] = None) -> Operation:
        op = Operation(type="insert", position=position, content=content, attributes=attributes,
                       client_id=self.client_id, block_index=block_index)
        return op

    def create_delete(self, block_index: int, position: int, length: int) -> Operation:
        return Operation(type="delete", position=position, length=length,
                         client_id=self.client_id, block_index=block_index)

    def create_format(self, block_index: int, position: int, length: int, attributes: Dict[str, Any]) -> Operation:
        return Operation(type="format", position=position, length=length, attributes=attributes,
                         client_id=self.client_id, block_index=block_index)

    def apply_local(self, doc: Any, op: Operation) -> None:
        """Apply operation to local document model."""
        if op.type == "insert" and 0 <= op.block_index < len(doc.blocks):
            block = doc.blocks[op.block_index]
            pos = max(0, min(op.position, len(block.text)))
            block.text = block.text[:pos] + op.content + block.text[pos:]
            # shift marks
            for m in block.marks:
                if m.start >= pos:
                    m.start += len(op.content)
                    m.end += len(op.content)
        elif op.type == "delete" and 0 <= op.block_index < len(doc.blocks):
            block = doc.blocks[op.block_index]
            end = min(op.position + op.length, len(block.text))
            block.text = block.text[:op.position] + block.text[end:]
        elif op.type == "format" and 0 <= op.block_index < len(doc.blocks):
            block = doc.blocks[op.block_index]
            # simplified mark application
            mark = {"start": op.position, "end": op.position + op.length, "attributes": op.attributes or {}}
            block.marks.append(type("M", (), mark)())
        self.history.append(op)
        doc._bump_version()

    def transform_op_0(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 0.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_0(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_1(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 1.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_1(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_2(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 2.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_2(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_3(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 3.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_3(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_4(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 4.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_4(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_5(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 5.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_5(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_6(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 6.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_6(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_7(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 7.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_7(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_8(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 8.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_8(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_9(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 9.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_9(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_10(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 10.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_10(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_11(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 11.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_11(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_12(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 12.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_12(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_13(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 13.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_13(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_14(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 14.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_14(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_15(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 15.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_15(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_16(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 16.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_16(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_17(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 17.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_17(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_18(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 18.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_18(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_19(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 19.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_19(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_20(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 20.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_20(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_21(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 21.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_21(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_22(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 22.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_22(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_23(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 23.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_23(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_24(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 24.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_24(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_25(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 25.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_25(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_26(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 26.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_26(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_27(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 27.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_27(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_28(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 28.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_28(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_29(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 29.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_29(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_30(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 30.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_30(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_31(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 31.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_31(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_32(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 32.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_32(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_33(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 33.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_33(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_34(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 34.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_34(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_35(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 35.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_35(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_36(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 36.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_36(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_37(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 37.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_37(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_38(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 38.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_38(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_39(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 39.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_39(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_40(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 40.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_40(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_41(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 41.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_41(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_42(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 42.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_42(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_43(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 43.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_43(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_44(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 44.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_44(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_45(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 45.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_45(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_46(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 46.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_46(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_47(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 47.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_47(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_48(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 48.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_48(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_49(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 49.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_49(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_50(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 50.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_50(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_51(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 51.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_51(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_52(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 52.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_52(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_53(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 53.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_53(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_54(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 54.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_54(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_55(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 55.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_55(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_56(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 56.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_56(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_57(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 57.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_57(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_58(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 58.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_58(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_59(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 59.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_59(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_60(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 60.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_60(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_61(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 61.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_61(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_62(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 62.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_62(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_63(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 63.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_63(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_64(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 64.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_64(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_65(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 65.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_65(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_66(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 66.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_66(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_67(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 67.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_67(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_68(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 68.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_68(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_69(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 69.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_69(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_70(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 70.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_70(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_71(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 71.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_71(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_72(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 72.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_72(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_73(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 73.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_73(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_74(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 74.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_74(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_75(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 75.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_75(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_76(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 76.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_76(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_77(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 77.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_77(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_78(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 78.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_78(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_79(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 79.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_79(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_80(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 80.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_80(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_81(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 81.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_81(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_82(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 82.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_82(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_83(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 83.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_83(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_84(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 84.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_84(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_85(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 85.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_85(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_86(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 86.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_86(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_87(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 87.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_87(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_88(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 88.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_88(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_89(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 89.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_89(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_90(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 90.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_90(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_91(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 91.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_91(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_92(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 92.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_92(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_93(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 93.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_93(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_94(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 94.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_94(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_95(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 95.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_95(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_96(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 96.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_96(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_97(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 97.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_97(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_98(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 98.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_98(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_99(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 99.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_99(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_100(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 100.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_100(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_101(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 101.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_101(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_102(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 102.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_102(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_103(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 103.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_103(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_104(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 104.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_104(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_105(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 105.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_105(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_106(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 106.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_106(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_107(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 107.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_107(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_108(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 108.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_108(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_109(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 109.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_109(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_110(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 110.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_110(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_111(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 111.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_111(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_112(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 112.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_112(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_113(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 113.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_113(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_114(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 114.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_114(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_115(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 115.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_115(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_116(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 116.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_116(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_117(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 117.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_117(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_118(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 118.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_118(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_119(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 119.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_119(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_120(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 120.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_120(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_121(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 121.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_121(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_122(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 122.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_122(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_123(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 123.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_123(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_124(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 124.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_124(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_125(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 125.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_125(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_126(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 126.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_126(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_127(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 127.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_127(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_128(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 128.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_128(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_129(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 129.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_129(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_130(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 130.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_130(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_131(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 131.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_131(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_132(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 132.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_132(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_133(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 133.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_133(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_134(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 134.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_134(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_135(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 135.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_135(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_136(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 136.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_136(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_137(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 137.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_137(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_138(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 138.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_138(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_139(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 139.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_139(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_140(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 140.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_140(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_141(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 141.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_141(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_142(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 142.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_142(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_143(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 143.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_143(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_144(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 144.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_144(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_145(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 145.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_145(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_146(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 146.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_146(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_147(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 147.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_147(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_148(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 148.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_148(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True

    def transform_op_149(self, op: Operation, concurrent: Operation) -> Operation:
        """Operational transformation helper 149.
        Transforms op against concurrent operation for merge.
        Used in both OT and CRDT fallback paths.
        """
        if op.type == "insert" and concurrent.type == "insert":
            if concurrent.position <= op.position:
                op.position += len(concurrent.content)
        elif op.type == "delete" and concurrent.type == "insert":
            if concurrent.position < op.position:
                op.position += len(concurrent.content)
        # Additional cases for format, etc.
        return op

    def validate_op_149(self, op: Operation) -> bool:
        if op.position < 0 or op.length < 0:
            return False
        return True
