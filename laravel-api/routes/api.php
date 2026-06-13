<?php

use App\Http\Controllers\PostController;
use Illuminate\Support\Facades\Route;

Route::get('/posts', [PostController::class, 'index']);

/**
 * @OA\Get(
 *     path="/api/health",
 *     tags={"Health"},
 *     summary="API health check",
 *     description="Check if the API server is running and operational",
 *     operationId="healthCheck",
 *     @OA\Response(
 *         response=200,
 *         description="API is healthy and operational",
 *         @OA\JsonContent(
 *             @OA\Property(property="status", type="string", example="ok"),
 *             @OA\Property(property="message", type="string", example="Ethiopian Posts API is running")
 *         )
 *     )
 * )
 */
Route::get('/health', function () {
    return response()->json([
        'status' => 'ok',
        'message' => 'Ethiopian Posts API is running'
    ]);
});
