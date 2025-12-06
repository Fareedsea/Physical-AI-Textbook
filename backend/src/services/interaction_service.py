from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
from src.models.interaction import InteractionLog
from src.utils.exceptions import DatabaseException
import logging
import uuid

logger = logging.getLogger(__name__)


class InteractionService:
    def __init__(self):
        pass

    def log_interaction(self, db: Session, interaction_data: Dict[str, Any]) -> InteractionLog:
        """
        Log user interaction for analytics
        """
        try:
            interaction = InteractionLog(
                query_id=interaction_data["query_id"],
                response_id=interaction_data["response_id"],
                duration=interaction_data["duration"],
                feedback=interaction_data.get("feedback"),
                page_url=interaction_data.get("page_url"),
                session_id=interaction_data.get("session_id", str(uuid.uuid4()))
            )

            db.add(interaction)
            db.commit()
            db.refresh(interaction)

            return interaction
        except Exception as e:
            db.rollback()
            logger.error(f"Error logging interaction: {str(e)}")
            raise DatabaseException(f"Failed to log interaction: {str(e)}")

    def get_interaction_stats(self, db: Session) -> Dict[str, Any]:
        """
        Get interaction statistics for analytics
        """
        try:
            from sqlalchemy import func

            # Count total interactions
            total_interactions = db.query(InteractionLog).count()

            # Count interactions with feedback
            positive_feedback = db.query(InteractionLog).filter(InteractionLog.feedback == "positive").count()
            negative_feedback = db.query(InteractionLog).filter(InteractionLog.feedback == "negative").count()

            # Average duration
            avg_duration_result = db.query(func.avg(InteractionLog.duration)).scalar()
            avg_duration = float(avg_duration_result) if avg_duration_result is not None else 0.0

            # Recent interactions (last 10)
            recent_interactions = db.query(InteractionLog).order_by(InteractionLog.timestamp.desc()).limit(10).all()

            return {
                "total_interactions": total_interactions,
                "positive_feedback_count": positive_feedback,
                "negative_feedback_count": negative_feedback,
                "positive_feedback_rate": positive_feedback / total_interactions if total_interactions > 0 else 0,
                "average_duration": avg_duration,
                "recent_interactions": [
                    {
                        "id": interaction.id,
                        "duration": interaction.duration,
                        "feedback": interaction.feedback,
                        "timestamp": interaction.timestamp.isoformat()
                    }
                    for interaction in recent_interactions
                ]
            }
        except Exception as e:
            logger.error(f"Error getting interaction stats: {str(e)}")
            raise DatabaseException(f"Failed to get interaction stats: {str(e)}")

    def get_interactions_by_session(self, db: Session, session_id: str) -> list:
        """
        Get interactions for a specific session
        """
        try:
            interactions = db.query(InteractionLog).filter(InteractionLog.session_id == session_id).all()
            return interactions
        except Exception as e:
            logger.error(f"Error getting interactions by session: {str(e)}")
            raise DatabaseException(f"Failed to get interactions by session: {str(e)}")