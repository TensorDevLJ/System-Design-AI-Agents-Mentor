"""Roadmap repository."""

import re
from typing import List, Optional

from sqlalchemy.orm import Session

from config.constants import DEFAULT_ROADMAP_WEEKS
from database.models import Roadmap, Topic


class RoadmapRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_active_roadmap(self, user_id: int) -> Optional[Roadmap]:
        return (
            self.db.query(Roadmap)
            .filter(Roadmap.user_id == user_id, Roadmap.is_active == True)
            .first()
        )

    def create_roadmap(self, user_id: int, weeks: list = None, title: str = "My Learning Roadmap") -> Roadmap:
        # Deactivate existing roadmaps
        self.db.query(Roadmap).filter(
            Roadmap.user_id == user_id, Roadmap.is_active == True
        ).update({"is_active": False})

        roadmap = Roadmap(user_id=user_id, title=title, weeks=weeks or DEFAULT_ROADMAP_WEEKS)
        self.db.add(roadmap)
        self.db.commit()
        self.db.refresh(roadmap)

        self._create_topics_from_weeks(roadmap)
        return roadmap

    def _create_topics_from_weeks(self, roadmap: Roadmap) -> None:
        order = 0
        for week_data in roadmap.weeks:
            week_num = week_data.get("week", 1)
            for topic_name in week_data.get("topics", []):
                topic = Topic(
                    roadmap_id=roadmap.id,
                    name=topic_name,
                    slug=self._slugify(topic_name),
                    week_number=week_num,
                    order_index=order,
                )
                self.db.add(topic)
                order += 1
        self.db.commit()

    def update_roadmap(self, roadmap: Roadmap, weeks: list) -> Roadmap:
        roadmap.weeks = weeks
        # Remove old topics and recreate
        self.db.query(Topic).filter(Topic.roadmap_id == roadmap.id).delete()
        self._create_topics_from_weeks(roadmap)
        self.db.commit()
        self.db.refresh(roadmap)
        return roadmap

    def get_topics(self, roadmap_id: int) -> List[Topic]:
        return (
            self.db.query(Topic)
            .filter(Topic.roadmap_id == roadmap_id)
            .order_by(Topic.order_index)
            .all()
        )

    def get_topic_by_slug(self, slug: str) -> Optional[Topic]:
        return self.db.query(Topic).filter(Topic.slug == slug).first()

    def update_topic_status(self, topic_id: int, status: str) -> Optional[Topic]:
        topic = self.db.query(Topic).filter(Topic.id == topic_id).first()
        if topic:
            topic.status = status
            self.db.commit()
            self.db.refresh(topic)
        return topic

    @staticmethod
    def _slugify(text: str) -> str:
        slug = text.lower().strip()
        slug = re.sub(r"[^\w\s-]", "", slug)
        slug = re.sub(r"[\s_]+", "-", slug)
        return slug
