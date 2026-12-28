# WACCCN

Wavelet-Based Multiscale Anisotropy-Aware Cell-Cell Communication Inference and Niche Segmentation

[Paper](https://dl.acm.org/doi/10.1145/3789938.3789958) · [Supplementary methods](Supplementary%20Methods.pdf) · [JMM 2026 abstract](https://meetings.ams.org/math/jmm2026/meetingapp.cgi/Paper/58821)

WACCCN uses wavelets to describe local tissue structure at multiple scales. These features help determine how strongly neighboring spots are connected in different directions.

![Synthetic texture, wavelet detail and weights from the center spot to its 12 neighbors](examples/preview.png)

The orange star marks the source. Compare the four diagonal neighbors at equal distances. Their colors show how the kernel weights vary with direction.

## Run the example

Use Python 3.12 in a fresh environment. No external data is required.

```bash
git clone https://github.com/superposedly/WACCCN.git
cd WACCCN
python -m pip install -r examples/requirements.txt
python -m examples.demo
```

The [demo](examples/demo.py) checks two-level wavelet reconstruction and kernel weights for 169 synthetic spots and 1,888 directed edges. It writes the figure, spot coordinates and kernel to `demo-output/`. Each row of `edges` in `kernel.npz` indexes a source and target in `spots.csv` (zero-based).

This example covers the wavelet and kernel stages only. Reproducing the paper’s communication scores and niche segmentation requires the study data and additional preprocessing.

## Research code

- [Wavelets](src/WACCCN/wavelet) and [spatial kernels](src/WACCCN/kernels)
- [Communication scoring](src/WACCCN/ccc_scoring), [graphs](src/WACCCN/graph) and [autoencoder](src/WACCCN/models/autoencoder)

## Acknowledgments

U-Net architecture, trained weights, and WSI methodology were adopted from:

- Dalí F. D. dos Santos, Paulo R. de Faria, Bruno A. N. Travençolo, Marcelo Z. do Nascimento, Automated detection of tumor regions from oral histological whole slide images using fully convolutional neural networks, Biomedical Signal Processing and Control, Volume 69, 2021, 102921, ISSN 1746-8094, https://doi.org/10.1016/j.bspc.2021.102921.

- Dalí F. D. dos Santos, Paulo R. de Faria, Bruno A. N. Travençolo, Marcelo Z. do Nascimento, Influence of Data Augmentation Strategies on the Segmentation of Oral Histological Images Using Fully Convolutional Neural Networks. J Digit Imaging (2023), https://doi.org/10.1007/s10278-023-00814-z

## License

The [MIT License](LICENSE) covers the original code written by WACCCN contributors. It excludes third-party code, model weights, datasets, the paper, and supplementary materials. Those materials retain their own terms.
