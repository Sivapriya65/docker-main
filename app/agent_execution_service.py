import asyncio
import json
import time
from datetime import datetime, timedelta

from config.settings import get_settings
from agent.duplciate_checker_agent import (
    duplicate_checker_agent
)
from agents.email_extractor_agent import (
    email_extractor_agent
)
from agents.followup_classifier_agent import (
    followup_classifier_agent
)
from agents.qualifier_agent import (
    qualifier_agent
)
from database.core.crud import BaseRepository
from database.models.models import Agent
from database.service.agent_service import (
    agent_ingestion_service,
)
from database.service.base_service import BaseService
from models.workflow.complaint_state import ComplaintState
from config.settings import get_settings
from orchestration.workflow_manager import Workflowstatus
from orchestration.services.agent_input_service import (handle_exception, llm_execute_with_retries)
from utils.logging.loggers import logger

agent_repo = BaseRepository(Agent)
base_service = BaseService()

settings = get_settings()

class AgentExecutionService:
    AGENT_REGIsTRY: dict[str, object] = {
        AgentName.FOLLOWUP_CLASSIFIER_AGENT.value: (
            followup_classifier_agent
        ),
        AgentName.EMAIL_EXTRACTOR_AGENT.value: (
            email_extractor_agent
        ),
        AgentName.DUPLICATE_CHECKER_AGENT.value: (
            duplicate_checker_agent
        ),
        AgentName.QUALIFIER_AGENT.value: (
            qualifier_agent
        ),
    }

    @staticmethod
    def get_agent_id(
        agent_name: str,
    ) -> int |None:
        record = base_service.execute(agent_repo.get_one,
                                      filters={"agent_name": agent_name
                                               },
                                    )
        return ((record.agent_id if record else None))

    @staticmethod
    def evaluate
                
    

