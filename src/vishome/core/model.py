from sqlalchemy import String, MetaData
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Model(DeclarativeBase):
    metadata = MetaData(naming_convention={
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    })

class Telemetry(Model):
    __tablename__ = "telemetry"

    time: Mapped[str] = mapped_column(String(32), primary_key=True)
    mode: Mapped[int]
    grid_frequency_hz: Mapped[float]
    ac_charging_power_w: Mapped[int]
    output_frequency_hz: Mapped[float]
    battery_current_a: Mapped[float]
    inverter_module_temp_c: Mapped[int]
    battery_voltage_v: Mapped[float]
    battery_soc_pct: Mapped[int]
    dc_module_temp_c: Mapped[int]
    pv_temp_c: Mapped[int]
    grid_voltage_v: Mapped[float]
    grid_power_w: Mapped[int]
    output_voltage_v: Mapped[float]
    battery_power_w: Mapped[int]
    output_current_a: Mapped[float]
    output_active_power_w: Mapped[int]
    output_apparent_power_va: Mapped[int]
    load_pct: Mapped[int]
    pv1_voltage_v: Mapped[float]
    pv1_current_a: Mapped[float]
    pv1_power_w: Mapped[int]
    pv2_voltage_v: Mapped[float]
    pv2_current_a: Mapped[float]
    pv2_power_w: Mapped[int]

class Settings(Model):
    __tablename__ = "settings"

    time: Mapped[str] = mapped_column(String(32), primary_key=True)
    output_mode: Mapped[int]
    main_output_priority: Mapped[int]
    output_voltage_setting_v: Mapped[float]
    output_frequency_setting_hz: Mapped[float]
    battery_type: Mapped[int]
    battery_overvoltage_protection_v: Mapped[float]
    charger_source_priority: Mapped[int]
    secondary_charging_priority: Mapped[int]
    max_charging_voltage_v: Mapped[float]
    floating_charge_voltage_v: Mapped[float]
    max_charging_current_a: Mapped[float]
    max_mains_charging_current_a: Mapped[float]
    mains_mode_low_voltage_protection_v: Mapped[float]
    off_grid_low_voltage_protection_v: Mapped[float]
    ac_mode_low_soc_protection_pct: Mapped[int]
    ac_mode_low_soc_recovery_pct: Mapped[int]
    battery_cutoff_soc_pct: Mapped[int]
    equalization_voltage_v: Mapped[float]
    equalization_time_min: Mapped[int]
    equalization_timeout_min: Mapped[int]
    equalization_interval_days: Mapped[int]
    input_mode: Mapped[int]
    buzzer_mode: Mapped[int]
    lcd_backlight: Mapped[int]
    auto_restart_after_overload: Mapped[int]
    auto_restart_after_overtemp: Mapped[int]
    remote_switch: Mapped[int]
    rated_power_w: Mapped[int]
    clock_year: Mapped[int]
    clock_month: Mapped[int]
    clock_day: Mapped[int]

