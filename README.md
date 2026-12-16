# FraudGuard course project

This repository contains the ten INFT 41000 FraudGuard notebooks and the code used to test a synthetic fraud detection system. The notebooks progress from a random forest baseline and deployment plan to a live AWS API, security, fairness analysis, load testing, MLOps, and an incident capstone.

## Run the notebooks

1. Use Python 3.12 and install the pinned packages in `requirements.txt`.
2. Open `notebook/Week01.ipynb` through `notebook/Week10.ipynb` in order.
3. The notebooks write generated artifacts to `data/` and model files to `models/`. Those local outputs are ignored by Git; later notebooks depend on them.
4. Run `python -m pytest tests/ -v` to check the data pipeline and deployment feature contract.

The [executed Week 10 notebook](notebook/Week10.ipynb) contains the final drift, capacity, fairness, and retraining results. The [GitHub Actions workflow](.github/workflows/ci.yml) runs the four tests on pushes and pull requests to `main`.

## AWS project status

Weeks 3 and 4 used live S3 in `us-east-2`. Weeks 5, 6, and 8 used an authenticated API on Elastic Beanstalk. The Elastic Beanstalk environment and temporary deployment resources were removed after the Week 8 load test. The S3 project bucket and locally generated files are separate from that teardown.

The transaction data and Week 10 incident are simulated. The AWS deployment, API requests, and load tests were live. Week 10's capacity estimate is illustrative because the Elastic Beanstalk policy scaled on CPU.
