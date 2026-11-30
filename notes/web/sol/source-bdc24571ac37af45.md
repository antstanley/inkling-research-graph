---
type: document
title: "1. Introduction — cuBLAS 13.5 documentation"
resource: https://docs.nvidia.com/cuda/cublas/index.html
description: Findings from the retrieved public document.
source_sha256: 5873879386ec236199aec27eb30fcd23ddd829bdfd65601f1b01b19d77262080
reading_scope: Full extracted publisher body
reviewed_chunks: 46
---

## Extracted text segment 1

- cuBLAS stores matrices in column-major order and uses 1-based indexing for compatibility with Fortran. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLAS floating-point emulation computes matrix products with lower-precision hardware and combines the partial results at full precision. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 2

- BF16x9 emulates FP32 arithmetic by expressing each FP32 operand as a weighted sum of three BF16 values. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLAS uses native FP64 when dynamic mantissa control determines that fixed-point emulation needs more mantissa bits than the configured limit allows. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 3

- CUDA streams let independent cuBLAS tasks overlap on the GPU when resources permit. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- Some cuBLAS GEMM algorithms split work along the K dimension to increase GPU occupancy. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 4

- All scalar arguments in a single cuBLAS call must use the same pointer mode. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cublasSideMode_t type specifies whether the dense matrix appears on the left or right side of the equation being solved. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 5

- By default, cuBLAS floating-point emulation supports signed infinities and NaN values. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- Using cuBLAS across multiple CUDA devices requires creating a separate handle for each device. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 6

- cublasGetMatrix copies a rectangular tile from GPU memory to host memory, with both matrices stored in column-major order. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cublasGetMatrixAsync uses the supplied CUDA stream to copy a matrix tile asynchronously with respect to the host. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 7

- cuBLAS lets callers configure logging at runtime and direct messages to standard output, standard error, or a file. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS AXPY routines add a scalar multiple of the input vector to the destination vector and store the sum in the destination. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 8

- cuBLAS dot-product routines sum pairwise products from two vectors, advancing through each vector by its own stride. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS Euclidean norm routine uses multiple accumulation phases to avoid intermediate underflow and overflow. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 9

- The cuBLAS scal routines multiply the selected vector elements by a scalar and store the results in the same vector. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS gbmv routines multiply a banded matrix or its transpose or conjugate transpose by a vector, then combine the scaled product with a scaled output vector. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 10

- The cuBLAS sbmv routines perform matrix-vector multiplication with a symmetric banded matrix. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS spmv routines store the selected upper or lower triangle of a symmetric matrix in contiguous columns. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 11

- The cuBLAS syr routine updates a symmetric matrix by adding a scalar multiple of a vector's outer product with itself. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS tbsv routine solves a triangular banded linear system for one right-hand side. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 12

- The cuBLAS tpmv routines multiply a vector by a triangular matrix stored in packed format, replacing the vector with the result. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS tpsv routines solve a packed triangular linear system for one right-hand-side vector. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 13

- The cuBLAS Chpmv and Zhpmv routines multiply a Hermitian matrix by a vector using one triangle of the matrix packed contiguously by column. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS Cher2 and Zher2 routines apply a rank-2 update to a Hermitian matrix using two input vectors. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 14

- The cuBLAS routines cublasChpr and cublasZhpr apply a rank-1 update to a Hermitian matrix stored in packed format. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- Batched cuBLAS matrix-vector multiplication reads the addresses of each matrix, input vector, and output vector from caller-supplied pointer arrays. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 15

- cuBLAS strided batched GEMV locates each instance’s matrix and vectors using fixed offsets measured in elements. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS GEMM3M routines use Gauss’s algorithm to reduce the computational cost of complex matrix multiplication. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 16

- cuBLAS batched GEMM reads each operation’s input and output matrix addresses from caller-supplied pointer arrays. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLAS strided batched GEMM locates each input and output matrix using a fixed stride measured in elements. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 17

- cuBLAS grouped batched matrix multiplication allows matrix dimensions, leading dimensions, transpose settings, and scaling factors to vary between groups. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLAS symmetric matrix multiplication reads one stored triangle of matrix A and infers the other from symmetry. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 18

- cuBLAS syrkx uses a single matrix product for its symmetric rank-k update when that product is guaranteed to be symmetric. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLAS trmm writes the triangular matrix product to matrix C by default. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 19

- The batched cuBLAS TRSM routines solve multiple triangular linear systems, each with multiple right-hand sides. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS HEMM routines multiply a Hermitian matrix by another matrix, with the Hermitian factor on either side. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 20

- The cuBLAS her2k routines support the 64-bit integer interface. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS geam routines form a weighted sum of two matrices and allow each input to be transposed or conjugate-transposed. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 21

- The cuBLAS dgmm routine multiplies a matrix by a diagonal matrix on the left or right, as selected by the mode argument. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS getriBatched routine uses forward and backward triangular solves to invert matrices from their LU factors. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 22

- The cuBLAS documentation limits matinvBatched to square matrices with at most 32 rows and columns. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS geqrfBatched routine uses Householder reflections to compute a QR factorization for each matrix in the batch. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 23

- The cuBLAS trttp routine converts a triangular matrix to packed storage. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS documentation specifies that cublasGemmEx requires compute capability 5.0 or later. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 24

- cublasGemmBatchedEx reads each operation’s input and output matrix addresses from caller-supplied pointer arrays. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cublasGemmStridedBatchedEx uses fixed offsets measured in elements to locate successive input and output matrices in the batch. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 25

- cublasGemmGroupedBatchedEx multiplies matrices in groups. Operations within a group share matrix dimensions, leading dimensions, and transpose settings. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cublasCsyrkEx permits lower-precision input and output matrices while performing the computation in cuComplex. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 26

- The cuBLAS documentation says cublasCsyrk3mEx uses Gauss complexity reduction and can improve performance by up to 25%. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cublasNrm2Ex computes a vector's Euclidean norm in multiple accumulation phases to avoid intermediate underflow and overflow. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 27

- cuBLASLt lets users reuse the same matrix multiplication options with different inputs. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- When a matrix multiplication problem exceeds what a single kernel can handle, cuBLASLt attempts to split it and run the kernel on each part. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 28

- cuBLASLt caches the kernels selected by its heuristics for reuse on matching matrix multiplication problems. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- In cuBLASLt per-batch tensorwide scaling, each matrix in the batch gets a separate scaling factor. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 29

- One-dimensional block quantization treats missing entries in a partial output block as zeros. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- Experimental batch invariance makes an M or N slice of a matrix multiplication match the corresponding full result bit for bit when both calls use the same descriptor, K dimension, workspace size, and any specified split-K configuration. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 30

- cuBLASLt detects host CPU capabilities and can use specialized instructions to accelerate heuristic computations. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cuBLASLt can serialize and restore a matrix multiplication algorithm descriptor with the same library version, avoiding repeated configuration selection. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 31

- When cuBLASLt splits the K dimension into multiple parts, it computes the partial matrix products in parallel and combines them using the configured reduction scheme. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- In automatic alignment mode, cuBLASLt produces batch-invariant matrix multiplication results only when every call detects the same alignment class. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 32

- cuBLASLt can write the largest absolute value in the output matrix to device memory when matrix multiplication completes. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLASLt documentation says FP8 fast accumulation may improve speed on Ada and Hopper GPUs at the cost of accuracy because it skips periodic promotion of intermediate results to higher precision. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 33

- The cublasLtMatmulTile_t enum specifies matrix multiplication tile dimensions as row and column counts. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The number of shared memory buffers used to stage input elements determines the kernel’s pipeline depth. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 34

- cuBLASLt matrix transforms convert inputs to the scale type before scaling and summation, then convert the results to the output type before storing them. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- Each cuBLASLt handle is tied to a CUDA device, so applications using multiple devices need a separate handle for each device. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 35

- cublasLtMatmul computes D by scaling the product of A and B by alpha and adding C scaled by beta. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- cublasLtGetProperty writes the requested library property to the host memory address supplied by the caller. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 36

- cuBLASLt limits argument validation for grouped matrix multiplication because matrix shapes are stored exclusively on the GPU. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- When a CUDA stream is associated with a Green Context, cublasLtMatmulAlgoCheckForStream evaluates algorithm compatibility using that context’s streaming multiprocessor count and resource limits. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 37

- cublasLtMatmulAlgoGetHeuristic returns candidate matrix multiplication algorithms ranked from lowest to highest estimated compute time. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- When a CUDA stream belongs to a Green Context, cublasLtMatmulAlgoGetHeuristicForStream accounts for that context’s SM count and resource limits when selecting algorithms. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 38

- On success, cublasLtMatmulDescGetAttribute reports the number of bytes required for the queried attribute when the buffer size is zero. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- In a column-major matrix layout, the leading dimension is the stride between consecutive columns, measured in elements. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 39

- cublasLtMatrixTransform can reorder how matrix data is stored in memory. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLASXt API allocates memory across selected GPUs, distributes work among them, and returns results to the host. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 40

- cuBLASXt divides matrices into configurable square tiles and assigns the tiles to GPUs in round-robin order. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- When a tile computation and its input data reside on the same GPU, cuBLASXt uses the local data directly and skips the transfer for that data. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 41

- The cuBLASXt GEMM routines multiply two matrices and add the scaled prior output. The matrices use column-major storage. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- For cuBLASXt HEMM, the side parameter selects whether the Hermitian matrix appears on the left or right of the other matrix in the product. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 42

- The cuBLASXt syr2k routines store one triangle of the symmetric output matrix C and infer the other triangle from the stored entries. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLASXt herk routines set the imaginary components of the output matrix's diagonal entries to zero. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 43

- The cuBLASXt trsm routines solve triangular systems for multiple right-hand sides in one call. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLASXt trmm routines write the matrix product to C and support in-place operation when C points to B. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 44

- cuBLASDx is a preview API that lets CUDA kernels perform BLAS operations directly on the device. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- For an n-by-n symmetric matrix, the packed upper-triangular format stores n(n+1)/2 elements in contiguous column order. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 45

- cuBLAS uses one-based indexing and column-major storage for multidimensional data to simplify interoperability with Fortran. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- The cuBLAS Fortran thunking wrappers allocate GPU memory on each call and transfer data to the GPU before copying results back to CPU memory. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)

## Extracted text segment 46

- NVIDIA provides the document for informational purposes. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
- NVIDIA assigns customers responsibility for testing products in their intended applications. [Primary source](https://docs.nvidia.com/cuda/cublas/index.html)
