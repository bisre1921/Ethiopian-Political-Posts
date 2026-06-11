<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::create('posts', function (Blueprint $table) {
            $table->id();
            $table->string('source_url', 500)->unique();
            $table->text('content');
            $table->string('media_url', 500)->nullable();
            $table->string('page_name');
            $table->dateTime('post_date');
            $table->enum('classification', ['information', 'incident']);
            $table->timestamps();

            // Indexes
            $table->index('classification');
            $table->index('post_date');
        });
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('posts');
    }
};
