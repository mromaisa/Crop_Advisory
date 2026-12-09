
from datetime import date, datetime

from sqlalchemy import (
    String,
    Integer,
    Numeric,
    Date,
    DateTime,
    Boolean,
    Text,
    JSON,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    Index,
    func,
    text,
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)


# ==========================================================
# BASE
# ==========================================================

class Base(DeclarativeBase):
    pass


# ==========================================================
# 1. FARMER
# ==========================================================

class Farmer(Base):
    __tablename__ = "farmer"

    farmer_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    phone_number: Mapped[str] = mapped_column(
        String(15), nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True
    )

    cnic: Mapped[str] = mapped_column(
        String(15), nullable=False, unique=True
    )

    registration_date: Mapped[date] = mapped_column(
        Date, nullable=False, server_default=func.getdate()
    )

    farms: Mapped[list["Farm"]] = relationship(
        back_populates="farmer"
    )

    __table_args__ = (
        CheckConstraint(
            "LEN(phone_number) >= 10",
            name="chk_farmer_phone"
        ),
    )


# ==========================================================
# 2. LOCATION
# ==========================================================

class Location(Base):
    __tablename__ = "location"

    location_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    village_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    district: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    province: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    latitude: Mapped[float] = mapped_column(
        Numeric(9, 6), nullable=False
    )

    longitude: Mapped[float] = mapped_column(
        Numeric(9, 6), nullable=False
    )

    altitude: Mapped[float | None] = mapped_column(
        Numeric(8, 2), nullable=True
    )

    farms: Mapped[list["Farm"]] = relationship(
        back_populates="location"
    )

    weather_records: Mapped[list["WeatherRecord"]] = relationship(
        back_populates="location"
    )

    __table_args__ = (
        CheckConstraint(
            "latitude BETWEEN -90 AND 90",
            name="chk_location_latitude"
        ),
        CheckConstraint(
            "longitude BETWEEN -180 AND 180",
            name="chk_location_longitude"
        ),
        CheckConstraint(
            "altitude IS NULL OR altitude >= -500",
            name="chk_location_altitude"
        ),
    )


# ==========================================================
# 3. SEASON
# ==========================================================

class Season(Base):
    __tablename__ = "season"

    season_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    season_name: Mapped[str] = mapped_column(
        String(20), nullable=False, unique=True
    )

    crops: Mapped[list["Crop"]] = relationship(
        back_populates="season"
    )

    weather_records: Mapped[list["WeatherRecord"]] = relationship(
        back_populates="season"
    )


# ==========================================================
# 4. SOIL TYPE
# ==========================================================

class SoilType(Base):
    __tablename__ = "soil_type"

    soil_type_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    soil_name: Mapped[str] = mapped_column(
        String(50), nullable=False, unique=True
    )

    soil_profiles: Mapped[list["SoilProfile"]] = relationship(
        back_populates="soil_type"
    )

    crops: Mapped[list["Crop"]] = relationship(
        back_populates="soil_type"
    )


# ==========================================================
# 5. FARM
# ==========================================================

class Farm(Base):
    __tablename__ = "farm"

    farm_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    farmer_id: Mapped[int] = mapped_column(
        ForeignKey("farmer.farmer_id", ondelete="NO ACTION"),
        nullable=False
    )

    location_id: Mapped[int] = mapped_column(
        ForeignKey("location.location_id", ondelete="NO ACTION"),
        nullable=False
    )

    farm_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    area_acres: Mapped[float] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    farm_type: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    established_date: Mapped[date | None] = mapped_column(
        Date, nullable=True
    )

    farmer: Mapped["Farmer"] = relationship(
        back_populates="farms"
    )

    location: Mapped["Location"] = relationship(
        back_populates="farms"
    )

    soil_profiles: Mapped[list["SoilProfile"]] = relationship(
        back_populates="farm",
        cascade="all, delete-orphan"
    )

    advisories: Mapped[list["AdvisoryLog"]] = relationship(
        back_populates="farm"
    )

    __table_args__ = (
        CheckConstraint(
            "area_acres > 0",
            name="chk_farm_area"
        ),
        CheckConstraint(
            "farm_type IN ('Irrigated', 'Rainfed', 'Mixed')",
            name="chk_farm_type"
        ),
    )


# ==========================================================
# 6. WEATHER RECORD
# ==========================================================

class WeatherRecord(Base):
    __tablename__ = "weather_record"

    weather_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    location_id: Mapped[int] = mapped_column(
        ForeignKey("location.location_id", ondelete="NO ACTION"),
        nullable=False
    )

    season_id: Mapped[int] = mapped_column(
        ForeignKey("season.season_id", ondelete="NO ACTION"),
        nullable=False
    )

    record_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    avg_temp_c: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    min_temp_c: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    max_temp_c: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    rainfall_mm: Mapped[float] = mapped_column(
        Numeric(8, 2), nullable=False
    )

    humidity_pct: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    sunshine_hours: Mapped[float | None] = mapped_column(
        Numeric(5, 2), nullable=True
    )

    location: Mapped["Location"] = relationship(
        back_populates="weather_records"
    )

    season: Mapped["Season"] = relationship(
        back_populates="weather_records"
    )

    advisories: Mapped[list["AdvisoryLog"]] = relationship(
        back_populates="weather"
    )

    __table_args__ = (
        CheckConstraint(
            "min_temp_c <= avg_temp_c AND avg_temp_c <= max_temp_c",
            name="chk_weather_temperature_order"
        ),
        CheckConstraint(
            "rainfall_mm >= 0",
            name="chk_weather_rainfall"
        ),
        CheckConstraint(
            "humidity_pct BETWEEN 0 AND 100",
            name="chk_weather_humidity"
        ),
        CheckConstraint(
            "sunshine_hours IS NULL OR sunshine_hours BETWEEN 0 AND 24",
            name="chk_weather_sunshine"
        ),
        Index("ix_weather_location_date", "location_id", "record_date"),
    )


# ==========================================================
# 7. SOIL PROFILE
# ==========================================================

class SoilProfile(Base):
    __tablename__ = "soil_profile"

    soil_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    farm_id: Mapped[int] = mapped_column(
        ForeignKey("farm.farm_id", ondelete="CASCADE"),
        nullable=False
    )

    soil_type_id: Mapped[int] = mapped_column(
        ForeignKey("soil_type.soil_type_id", ondelete="NO ACTION"),
        nullable=False
    )

    ph_level: Mapped[float] = mapped_column(
        Numeric(4, 2), nullable=False
    )

    texture: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    organic_matter_pct: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    drainage_class: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    sample_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    farm: Mapped["Farm"] = relationship(
        back_populates="soil_profiles"
    )

    soil_type: Mapped["SoilType"] = relationship(
        back_populates="soil_profiles"
    )

    advisories: Mapped[list["AdvisoryLog"]] = relationship(
        back_populates="soil"
    )

    __table_args__ = (
        CheckConstraint(
            "ph_level BETWEEN 0 AND 14",
            name="chk_soil_ph"
        ),
        CheckConstraint(
            "organic_matter_pct BETWEEN 0 AND 100",
            name="chk_soil_organic_matter"
        ),
        CheckConstraint(
            "drainage_class IN ('Poor', 'Moderate', 'Good')",
            name="chk_soil_drainage"
        ),
        Index("ix_soil_farm_date", "farm_id", "sample_date"),
    )


# ==========================================================
# 8. CROP
# ==========================================================

class Crop(Base):
    __tablename__ = "crop"

    crop_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    crop_name: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True
    )

    crop_category: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    min_temp_c: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    max_temp_c: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    min_rainfall_mm: Mapped[float] = mapped_column(
        Numeric(8, 2), nullable=False
    )

    max_rainfall_mm: Mapped[float] = mapped_column(
        Numeric(8, 2), nullable=False
    )

    min_ph: Mapped[float] = mapped_column(
        Numeric(4, 2), nullable=False
    )

    max_ph: Mapped[float] = mapped_column(
        Numeric(4, 2), nullable=False
    )

    soil_type_id: Mapped[int] = mapped_column(
        ForeignKey("soil_type.soil_type_id", ondelete="NO ACTION"),
        nullable=False
    )

    season_id: Mapped[int] = mapped_column(
        ForeignKey("season.season_id", ondelete="NO ACTION"),
        nullable=False
    )

    duration_days: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    soil_type: Mapped["SoilType"] = relationship(
        back_populates="crops"
    )

    season: Mapped["Season"] = relationship(
        back_populates="crops"
    )

    recommendations: Mapped[list["CropRecommendation"]] = relationship(
        back_populates="crop"
    )

    __table_args__ = (
        CheckConstraint(
            "min_temp_c < max_temp_c",
            name="chk_crop_temperature_range"
        ),
        CheckConstraint(
            "min_rainfall_mm >= 0 AND min_rainfall_mm <= max_rainfall_mm",
            name="chk_crop_rainfall_range"
        ),
        CheckConstraint(
            "min_ph BETWEEN 0 AND 14 AND max_ph BETWEEN 0 AND 14 "
            "AND min_ph <= max_ph",
            name="chk_crop_ph_range"
        ),
        CheckConstraint(
            "duration_days > 0",
            name="chk_crop_duration"
        ),
        CheckConstraint(
            "crop_category IN ('Cereal', 'Fruit', 'Vegetable', "
            "'Legume', 'Cash Crop')",
            name="chk_crop_category"
        ),
    )


# ==========================================================
# 9. ADVISORY LOG
# ==========================================================

class AdvisoryLog(Base):
    __tablename__ = "advisory_log"

    advisory_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    farm_id: Mapped[int] = mapped_column(
        ForeignKey("farm.farm_id", ondelete="NO ACTION"),
        nullable=False
    )

    weather_id: Mapped[int] = mapped_column(
        ForeignKey("weather_record.weather_id", ondelete="NO ACTION"),
        nullable=False
    )

    soil_id: Mapped[int] = mapped_column(
        ForeignKey("soil_profile.soil_id", ondelete="NO ACTION"),
        nullable=False
    )

    generated_date: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.getdate()
    )

    advisory_notes: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'PENDING'")
    )

    farm: Mapped["Farm"] = relationship(
        back_populates="advisories"
    )

    weather: Mapped["WeatherRecord"] = relationship(
        back_populates="advisories"
    )

    soil: Mapped["SoilProfile"] = relationship(
        back_populates="advisories"
    )

    ai_runs: Mapped[list["AIRun"]] = relationship(
        back_populates="advisory",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('PENDING', 'COMPLETED', 'FAILED')",
            name="chk_advisory_status"
        ),
    )


# ==========================================================
# 10. AI MODEL
# ==========================================================

class AIModel(Base):
    __tablename__ = "ai_model"

    model_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    model_name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    task_type: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    version: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    framework: Mapped[str] = mapped_column(
        String(50), nullable=True
    )

    artifact_uri: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=text("1")
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.getdate()
    )

    ai_runs: Mapped[list["AIRun"]] = relationship(
        back_populates="model"
    )

    __table_args__ = (
        UniqueConstraint(
            "model_name", "version",
            name="uq_ai_model_version"
        ),
        CheckConstraint(
            "task_type IN ('CROP_RECOMMENDATION')",
            name="chk_ai_model_task"
        ),
    )


# ==========================================================
# 11. AI RUN
# ==========================================================

class AIRun(Base):
    __tablename__ = "ai_run"

    ai_run_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    model_id: Mapped[int] = mapped_column(
        ForeignKey("ai_model.model_id", ondelete="NO ACTION"),
        nullable=False
    )

    advisory_id: Mapped[int] = mapped_column(
        ForeignKey("advisory_log.advisory_id", ondelete="CASCADE"),
        nullable=False
    )

    run_status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'PENDING'")
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    execution_time_ms: Mapped[float | None] = mapped_column(
        Numeric(12, 2), nullable=True
    )

    input_snapshot: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )

    error_message: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    model: Mapped["AIModel"] = relationship(
        back_populates="ai_runs"
    )

    advisory: Mapped["AdvisoryLog"] = relationship(
        back_populates="ai_runs"
    )

    recommendations: Mapped[list["CropRecommendation"]] = relationship(
        back_populates="ai_run",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "run_status IN ('PENDING', 'RUNNING', 'COMPLETED', 'FAILED')",
            name="chk_ai_run_status"
        ),
        CheckConstraint(
            "execution_time_ms IS NULL OR execution_time_ms >= 0",
            name="chk_ai_execution_time"
        ),
        CheckConstraint(
            "completed_at IS NULL OR started_at IS NULL "
            "OR completed_at >= started_at",
            name="chk_ai_run_dates"
        ),
        Index("ix_ai_run_advisory", "advisory_id"),
    )


# ==========================================================
# 12. CROP RECOMMENDATION
# ==========================================================

class CropRecommendation(Base):
    __tablename__ = "crop_recommendation"

    recommendation_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    ai_run_id: Mapped[int] = mapped_column(
        ForeignKey("ai_run.ai_run_id", ondelete="CASCADE"),
        nullable=False
    )

    crop_id: Mapped[int] = mapped_column(
        ForeignKey("crop.crop_id", ondelete="NO ACTION"),
        nullable=False
    )

    rank: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    suitability_score: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )

    explanation: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    recommendation_notes: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    ai_run: Mapped["AIRun"] = relationship(
        back_populates="recommendations"
    )

    crop: Mapped["Crop"] = relationship(
        back_populates="recommendations"
    )

    __table_args__ = (
        UniqueConstraint(
            "ai_run_id", "crop_id",
            name="uq_recommendation_run_crop"
        ),
        UniqueConstraint(
            "ai_run_id", "rank",
            name="uq_recommendation_run_rank"
        ),
        CheckConstraint(
            "rank > 0",
            name="chk_recommendation_rank"
        ),
        CheckConstraint(
            "suitability_score BETWEEN 0 AND 100",
            name="chk_recommendation_score"
        ),
    )
