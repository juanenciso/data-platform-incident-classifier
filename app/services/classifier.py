from app.schemas.incident import ClassificationResult


def classify_incident(title: str, description: str) -> ClassificationResult:
    text = f"{title} {description}".lower()

    if "permission denied" in text or "access denied" in text or "unauthorized" in text:
        return ClassificationResult(
            category="permissions",
            severity="high",
            owning_team="cloud-infra",
            short_rationale="The incident indicates an access or authorization problem.",
            confidence=0.92,
        )

    if "airflow" in text or "dag" in text or "scheduler" in text:
        return ClassificationResult(
            category="orchestration",
            severity="medium",
            owning_team="data-platform",
            short_rationale="The issue appears related to workflow orchestration.",
            confidence=0.88,
        )

    if "spark" in text or "executor" in text or "shuffle" in text:
        return ClassificationResult(
            category="spark",
            severity="high",
            owning_team="data-engineering",
            short_rationale="The incident seems related to Spark execution or cluster behavior.",
            confidence=0.90,
        )

    if "timeout" in text or "dns" in text or "network" in text or "vnet" in text:
        return ClassificationResult(
            category="networking",
            severity="high",
            owning_team="cloud-infra",
            short_rationale="The incident suggests a network connectivity problem.",
            confidence=0.85,
        )

    if "adls" in text or "s3" in text or "blob" in text or "storage" in text:
        return ClassificationResult(
            category="storage",
            severity="medium",
            owning_team="cloud-infra",
            short_rationale="The issue appears related to cloud storage access or integration.",
            confidence=0.83,
        )

    if "deploy" in text or "release" in text or "rollout" in text:
        return ClassificationResult(
            category="deployment",
            severity="medium",
            owning_team="mlops",
            short_rationale="The incident seems linked to a deployment or release event.",
            confidence=0.80,
        )

    if "duplicate rows" in text or "null values" in text or "schema mismatch" in text:
        return ClassificationResult(
            category="data_quality",
            severity="medium",
            owning_team="analytics-engineering",
            short_rationale="The issue appears to affect data correctness or consistency.",
            confidence=0.84,
        )

    return ClassificationResult(
        category="unknown",
        severity="low",
        owning_team="unknown",
        short_rationale="The incident could not be confidently classified by the rule-based system.",
        confidence=0.50,
    )
