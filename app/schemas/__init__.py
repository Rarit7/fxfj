from app.schemas.substance import (
    SubstanceBase,
    SubstanceCreate,
    SubstanceUpdate,
    Substance,
)
from app.schemas.paper import (
    PaperBase,
    PaperCreate,
    PaperUpdate,
    Paper,
    PaperWithAssociations,
)
from app.schemas.paper_substance_association import (
    PaperSubstanceAssociationBase,
    PaperSubstanceAssociationCreate,
    PaperSubstanceAssociationUpdate,
    PaperSubstanceAssociationResponse,
    PaperSubstanceAssociationWithDetails,
)

__all__ = [
    # Substance schemas
    "SubstanceBase",
    "SubstanceCreate",
    "SubstanceUpdate",
    "Substance",
    # Paper schemas
    "PaperBase",
    "PaperCreate",
    "PaperUpdate",
    "Paper",
    "PaperWithAssociations",
    # Association schemas
    "PaperSubstanceAssociationBase",
    "PaperSubstanceAssociationCreate",
    "PaperSubstanceAssociationUpdate",
    "PaperSubstanceAssociationResponse",
    "PaperSubstanceAssociationWithDetails",
]
