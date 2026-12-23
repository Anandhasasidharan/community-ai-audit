"""
Core abstraction layer — all integration points are ABCs.
Any adapter/connector implementing the right interface just works.
"""

from .agent_session import AgentAuditSession, StepType, TraceStep
from .audit import AuditEngine
from .interfaces import (
    ImageModelAdapter,
    # Model adapters
    ModelAdapter,
    MultiModalAdapter,
    SecurityToolConnector,
    # SIEM / Security connectors
    SIEMConnector,
    TextModelAdapter,
    ThreatIntelConnector,
)
from .rbac import AccessControl, PermissionError, RBACConfig
from .registry import (
    AdapterRegistry,
    ConnectorRegistry,
    PluginRegistry,
)
from .scheduler import AuditScheduler
from .tracing import ExecutionTrace, Replayer, TraceExporter

__all__ = [
    # Interfaces
    "ModelAdapter",
    "TextModelAdapter",
    "ImageModelAdapter",
    "MultiModalAdapter",
    "SIEMConnector",
    "SecurityToolConnector",
    "ThreatIntelConnector",
    # Registries
    "PluginRegistry",
    "AdapterRegistry",
    "ConnectorRegistry",
    # Engine
    "AuditEngine",
    # Scheduler
    "AuditScheduler",
    # RBAC
    "RBACConfig",
    "AccessControl",
    "PermissionError",
    # Agent session
    "AgentAuditSession",
    "TraceStep",
    "StepType",
    # Tracing
    "ExecutionTrace",
    "Replayer",
    "TraceExporter",
]
