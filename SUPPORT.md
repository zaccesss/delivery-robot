# Support

## Common questions

- **`No module named robot`:** run `pip install -e .` in the repository folder, with your virtual environment switched on.
- **`No module named tensorflow`:** only notebook 5 needs it. Install it with `pip install -e ".[digits]"` or leave that notebook out.
- **`_tf_api_names` appears in an error from notebook 5:** NumPy is newer than TensorFlow can use. `pip install "numpy<2.6"` fixes it.
- **pip cannot find TensorFlow for my Python:** TensorFlow is often a version behind. Try Python 3.12.
- **My numbers in notebook 5 are a little different:** that is expected. [docs/results.md](docs/results.md) says why.
- **A chart in `images/` changed after I ran a notebook:** running one draws its charts again. `git checkout images` puts them back.

## Asking

- **Something is wrong or unclear:** [open an issue](https://github.com/zaccesss/delivery-robot/issues/new/choose) and pick the form that fits.
- **A question about the project:** email [eng@isaacadjei.me](mailto:eng@isaacadjei.me).
- **Anything else:** use [my contact page](https://isaacadjei.me/contact).
