"""Codyssey 문제 7: MissionComputer 구현."""

from __future__ import annotations

import json
import random
import time
from datetime import datetime
from pathlib import Path
from typing import Dict


class DummySensor:
    """문제 6과 동일한 더미 센서."""

    def __init__(self) -> None:
        self.env_values: Dict[str, float] = {
            'mars_base_internal_temperature': 0.0,
            'mars_base_external_temperature': 0.0,
            'mars_base_internal_humidity': 0.0,
            'mars_base_external_illuminance': 0.0,
            'mars_base_internal_co2': 0.0,
            'mars_base_internal_oxygen': 0.0,
        }

    def set_env(self) -> None:
        self.env_values['mars_base_internal_temperature'] = round(random.uniform(18.0, 30.0), 2)
        self.env_values['mars_base_external_temperature'] = round(random.uniform(0.0, 21.0), 2)
        self.env_values['mars_base_internal_humidity'] = round(random.uniform(50.0, 60.0), 2)
        self.env_values['mars_base_external_illuminance'] = round(random.uniform(500.0, 715.0), 2)
        self.env_values['mars_base_internal_co2'] = round(random.uniform(0.02, 0.1), 4)
        self.env_values['mars_base_internal_oxygen'] = round(random.uniform(4.0, 7.0), 2)

    def get_env(self) -> Dict[str, float]:
        return self.env_values


class MissionComputer:
    """센서값을 주기적으로 수집·출력하는 미션 컴퓨터."""

    def __init__(self, ds: DummySensor) -> None:
        self.ds = ds
        self.env_values: Dict[str, float] = {
            'mars_base_internal_temperature': 0.0,
            'mars_base_external_temperature': 0.0,
            'mars_base_internal_humidity': 0.0,
            'mars_base_external_illuminance': 0.0,
            'mars_base_internal_co2': 0.0,
            'mars_base_internal_oxygen': 0.0,
        }

    def get_sensor_data(self) -> None:
        """센서값을 env_values에 담고 JSON 출력을 5초마다 반복."""
        try:
            while True:
                self.ds.set_env()
                self.env_values = self.ds.get_env().copy()
                print(json.dumps(self.env_values, ensure_ascii=False))
                self._write_log(self.env_values)
                time.sleep(5)
        except KeyboardInterrupt:
            # 보너스 과제 문구(과제 PDF 오타 그대로)
            print('Sytem stoped….')

    @staticmethod
    def _write_log(env_values: Dict[str, float]) -> None:
        try:
            log_dir = Path(__file__).resolve().parent / 'logs'
            log_dir.mkdir(exist_ok=True)
            log_file = log_dir / 'sensor_stream.log'
            payload = {'timestamp': datetime.now().isoformat(timespec='seconds')}
            payload.update(env_values)
            with log_file.open('a', encoding='utf-8') as file:
                file.write(json.dumps(payload, ensure_ascii=False) + '\n')
        except OSError:
            pass


def main() -> None:
    """DummySensor를 ds로 두고 RunComputer에서 get_sensor_data() 실행."""
    ds = DummySensor()
    RunComputer = MissionComputer(ds)
    RunComputer.get_sensor_data()


if __name__ == '__main__':
    main()
